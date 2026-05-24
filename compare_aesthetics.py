#!/usr/bin/env python3
"""
Pairwise aesthetic comparison of webpage screenshots using vision LLM.
Based on compare_all_models_with_tie_v2_four.py
"""
import json
import base64
import asyncio
import aiohttp
import re
import csv
from pathlib import Path
from datetime import datetime
from PIL import Image
import io
import logging
from typing import Dict, List, Tuple, Optional
from itertools import combinations

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("comparison.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

from config import (
    SCREENSHOTS_DIR, RESULTS_DIR,
    JUDGE_API_URL, JUDGE_API_KEY, JUDGE_MODEL,
    MAX_COMPARE_CONCURRENT, COMPARE_TIMEOUT, MAX_RETRIES
)


def encode_image(image_path: Path, max_size: int = 1024, quality: int = 85) -> str:
    """Encode image to base64 with compression"""
    try:
        img = Image.open(image_path)
        if img.width > max_size or img.height > max_size:
            ratio = min(max_size / img.width, max_size / img.height)
            new_width = int(img.width * ratio)
            new_height = int(img.height * ratio)
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG', quality=quality, optimize=True)
        buffer.seek(0)
        return base64.b64encode(buffer.read()).decode('utf-8')
    except Exception as e:
        logger.warning(f"Image compression failed, using original: {e}")
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode('utf-8')


def parse_verdict(content: str) -> str:
    """Parse verdict from model output: A / B / Tie"""
    # Match format: [Final Verdict]A or [Final Verdict]B or [Final Verdict]Tie
    m = re.search(r"【最终裁决】\s*(A|B|Tie)", content, re.IGNORECASE)
    if m:
        result = m.group(1).upper()
        return "Tie" if result == "TIE" else result

    # Fallback patterns
    if re.search(r"【最终裁决】\s*图?\s*A", content):
        return "A"
    if re.search(r"【最终裁决】\s*图?\s*B", content):
        return "B"
    if re.search(r"【最终裁决】\s*(平局|Tie)", content, re.IGNORECASE):
        return "Tie"

    logger.warning(f"Cannot parse verdict: {content[:150]}...")
    return ""


COMPARISON_PROMPT = """【指令】 作为资深 UI 审计专家，请直接对比图 A 和 图 B 的视觉美观度。

【评审维度】
1. 布局与专业度：对齐是否严谨，间距是否合理，整体布局是否美观。
2. 视觉层级：信息层级是否清晰，重点内容是否突出，视觉引导是否合理。
3. 色彩与风格：配色是否和谐，风格是否统一，是否符合现代网页设计审美标准。

【输出格式要求】
请按以下格式输出：

【最终裁决】X

【理由】
（两句话简述理由）

其中 X 只能是以下三个值之一：
- A（图 A 视觉效果更好）
- B（图 B 视觉效果更好）
- Tie（两者视觉效果相当，难分高下）"""


async def compare_pair(
    session: aiohttp.ClientSession,
    semaphore: asyncio.Semaphore,
    task_id: str,
    model_a: str,
    model_b: str,
    image_a_path: Path,
    image_b_path: Path,
    swapped: bool = False
) -> dict:
    """
    Compare two screenshots.

    Args:
        swapped: If True, images are swapped (for consistency check)

    Returns:
        Comparison result dict
    """
    compared_pair = f"{model_a} vs {model_b}"
    swap_info = "(swapped)" if swapped else ""

    # Check if images exist
    if not image_a_path.exists():
        return {
            "task_id": task_id,
            "model_a": model_a,
            "model_b": model_b,
            "swapped": swapped,
            "status": "missing",
            "choice": "Missing",
            "error": f"Missing: {image_a_path.name}"
        }
    if not image_b_path.exists():
        return {
            "task_id": task_id,
            "model_a": model_a,
            "model_b": model_b,
            "swapped": swapped,
            "status": "missing",
            "choice": "Missing",
            "error": f"Missing: {image_b_path.name}"
        }

    async with semaphore:
        for attempt in range(MAX_RETRIES + 1):
            try:
                image_a_base64 = encode_image(image_a_path)
                image_b_base64 = encode_image(image_b_path)

                payload = {
                    "model": JUDGE_MODEL,
                    "messages": [
                        {
                            "role": "user",
                            "content": [
                                {"type": "text", "text": COMPARISON_PROMPT},
                                {"type": "text", "text": "\n\n以下是两张需要对比的截图：\n\n图 A:"},
                                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_a_base64}", "detail": "high"}},
                                {"type": "text", "text": "\n图 B:"},
                                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_b_base64}", "detail": "high"}},
                                {"type": "text", "text": "\n请对比这两张图片并给出结论。"}
                            ]
                        }
                    ],
                    "stream": False
                }

                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {JUDGE_API_KEY}"
                }

                async with session.post(
                    JUDGE_API_URL,
                    json=payload,
                    headers=headers,
                    timeout=aiohttp.ClientTimeout(total=COMPARE_TIMEOUT)
                ) as response:
                    if response.status != 200:
                        text = await response.text()
                        logger.error(f"[{task_id}] API error {response.status}: {text[:200]}")
                        return {
                            "task_id": task_id,
                            "model_a": model_a,
                            "model_b": model_b,
                            "swapped": swapped,
                            "status": "error",
                            "error": f"HTTP {response.status}"
                        }

                    result = await response.json()
                    if "choices" not in result or len(result["choices"]) == 0:
                        return {
                            "task_id": task_id,
                            "model_a": model_a,
                            "model_b": model_b,
                            "swapped": swapped,
                            "status": "error",
                            "error": "No choices in response"
                        }

                    content = result["choices"][0]["message"]["content"]
                    usage = result.get("usage", {})

                    # Check empty content
                    if not content or not content.strip():
                        if attempt < MAX_RETRIES:
                            logger.warning(f"[{task_id}] {compared_pair} {swap_info}: Empty response, retry ({attempt + 1}/{MAX_RETRIES})")
                            await asyncio.sleep(2)
                            continue
                        return {
                            "task_id": task_id,
                            "model_a": model_a,
                            "model_b": model_b,
                            "swapped": swapped,
                            "status": "error",
                            "error": "Empty response"
                        }

                    # Parse verdict
                    choice = parse_verdict(content)

                    if not choice:
                        if attempt < MAX_RETRIES:
                            logger.warning(f"[{task_id}] {compared_pair} {swap_info}: Parse failed, retry ({attempt + 1}/{MAX_RETRIES})")
                            await asyncio.sleep(2)
                            continue
                        return {
                            "task_id": task_id,
                            "model_a": model_a,
                            "model_b": model_b,
                            "swapped": swapped,
                            "status": "parse_error",
                            "choice": "",
                            "content": content
                        }

                    logger.info(f"[{task_id}] {compared_pair} {swap_info}: {choice}")

                    return {
                        "task_id": task_id,
                        "model_a": model_a,
                        "model_b": model_b,
                        "swapped": swapped,
                        "status": "success",
                        "choice": choice,
                        "content": content,
                        "prompt_tokens": usage.get("prompt_tokens", 0),
                        "completion_tokens": usage.get("completion_tokens", 0)
                    }

            except asyncio.TimeoutError:
                if attempt < MAX_RETRIES:
                    logger.warning(f"[{task_id}] {compared_pair} {swap_info}: Timeout, retry ({attempt + 1}/{MAX_RETRIES})")
                    await asyncio.sleep(2)
                    continue
                return {
                    "task_id": task_id,
                    "model_a": model_a,
                    "model_b": model_b,
                    "swapped": swapped,
                    "status": "error",
                    "error": "Timeout"
                }
            except Exception as e:
                logger.error(f"[{task_id}] {compared_pair} {swap_info}: Exception: {e}")
                return {
                    "task_id": task_id,
                    "model_a": model_a,
                    "model_b": model_b,
                    "swapped": swapped,
                    "status": "error",
                    "error": str(e)
                }

        return {
            "task_id": task_id,
            "model_a": model_a,
            "model_b": model_b,
            "swapped": swapped,
            "status": "error",
            "error": "Unknown error"
        }


def scan_screenshots(screenshots_dir: Path) -> Dict[str, Dict[str, Path]]:
    """
    Scan screenshots directory.

    Expected structure:
        screenshots_dir/
            task_id_1/
                model_a.png
                model_b.png
            task_id_2/
                ...

    Returns:
        {task_id: {model: screenshot_path, ...}, ...}
    """
    result = {}

    if not screenshots_dir.exists():
        logger.error(f"Screenshots directory not found: {screenshots_dir}")
        return result

    for task_dir in screenshots_dir.iterdir():
        if not task_dir.is_dir() or task_dir.name.startswith("."):
            continue

        task_id = task_dir.name
        result[task_id] = {}

        for img_file in task_dir.glob("*.png"):
            model = img_file.stem
            result[task_id][model] = img_file

    return result


def generate_pairs(models: List[str], do_swap: bool = True, anchor_model: str = None) -> List[Tuple[str, str, bool]]:
    """
    Generate all pairs for comparison.

    Args:
        models: List of model names
        do_swap: If True, also generate swapped pairs
        anchor_model: If set, only generate pairs that include this model

    Returns:
        List of (model_a, model_b, swapped)
    """
    pairs = []
    for a, b in combinations(models, 2):
        if anchor_model and anchor_model not in (a, b):
            continue
        pairs.append((a, b, False))
        if do_swap:
            pairs.append((b, a, True))
    return pairs


async def compare_all(
    screenshots: Dict[str, Dict[str, Path]],
    do_swap: bool = True,
    anchor_model: str = None,
    existing_results_path: Path = None
) -> List[dict]:
    """
    Run all pairwise comparisons.

    Args:
        screenshots: {task_id: {model: path, ...}, ...}
        do_swap: Whether to do swapped comparisons for consistency check
        existing_results_path: Path to existing results JSON to skip already-done pairs

    Returns:
        List of comparison results
    """
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Load existing results to skip already-done pairs
    existing_results = []
    done_keys = set()
    if existing_results_path and existing_results_path.exists():
        with open(existing_results_path, encoding="utf-8") as f:
            existing_results = json.load(f)
        for r in existing_results:
            if r.get("status") == "success":
                done_keys.add((r["task_id"], r["model_a"], r["model_b"], r["swapped"]))
        logger.info(f"Loaded {len(existing_results)} existing results, {len(done_keys)} already done")

    # Build comparison tasks
    comparison_tasks = []
    skipped = 0
    for task_id, models in screenshots.items():
        model_names = list(models.keys())
        pairs = generate_pairs(model_names, do_swap, anchor_model=anchor_model)

        for model_a, model_b, swapped in pairs:
            if (task_id, model_a, model_b, swapped) in done_keys:
                skipped += 1
                continue
            comparison_tasks.append({
                "task_id": task_id,
                "model_a": model_a,
                "model_b": model_b,
                "img_a": models[model_a],
                "img_b": models[model_b],
                "swapped": swapped
            })

    logger.info(f"Total comparison tasks: {len(comparison_tasks)} (skipped {skipped} already done)")

    # Run comparisons
    semaphore = asyncio.Semaphore(MAX_COMPARE_CONCURRENT)
    results = []

    async with aiohttp.ClientSession() as session:
        tasks = [
            compare_pair(
                session, semaphore,
                t["task_id"],
                t["model_a"], t["model_b"],
                t["img_a"], t["img_b"],
                t["swapped"]
            )
            for t in comparison_tasks
        ]

        start_time = datetime.now()
        logger.info(f"Starting comparisons (concurrent: {MAX_COMPARE_CONCURRENT})")

        results = await asyncio.gather(*tasks)

        elapsed = (datetime.now() - start_time).total_seconds()
        logger.info(f"Completed in {elapsed:.1f}s")

    # Merge with existing results
    all_results = existing_results + list(results)

    # Stats (new only)
    success = sum(1 for r in results if r.get("status") == "success")
    missing = sum(1 for r in results if r.get("status") == "missing")
    parse_error = sum(1 for r in results if r.get("status") == "parse_error")
    errors = sum(1 for r in results if r.get("status") == "error")

    logger.info(f"New: Success={success}, Missing={missing}, Parse Error={parse_error}, Error={errors}")
    logger.info(f"Total (incl. existing): {len(all_results)}")

    return all_results


def save_results(results: List[dict], output_dir: Path = None):
    """Save comparison results to JSON and CSV"""
    if output_dir is None:
        output_dir = RESULTS_DIR

    output_dir.mkdir(parents=True, exist_ok=True)

    # Save JSON
    json_file = output_dir / f"comparison_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    logger.info(f"Results saved to: {json_file}")

    # Save CSV summary
    csv_file = output_dir / "comparison_summary.csv"
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["task_id", "model_a", "model_b", "swapped", "choice", "status"])
        for r in results:
            writer.writerow([
                r.get("task_id", ""),
                r.get("model_a", ""),
                r.get("model_b", ""),
                r.get("swapped", False),
                r.get("choice", ""),
                r.get("status", "")
            ])
    logger.info(f"Summary saved to: {csv_file}")

    return json_file


async def main():
    """Main entry point"""
    logger.info("=" * 60)
    logger.info("Webpage Aesthetics Comparison")
    logger.info("=" * 60)

    # Scan screenshots
    logger.info(f"\nScanning screenshots in: {SCREENSHOTS_DIR}")
    screenshots = scan_screenshots(SCREENSHOTS_DIR)

    if not screenshots:
        logger.error("No screenshots found")
        return

    task_count = len(screenshots)
    model_set = set()
    for models in screenshots.values():
        model_set.update(models.keys())

    logger.info(f"Found {task_count} tasks, {len(model_set)} models")
    logger.info(f"Models: {sorted(model_set)}")

    # Run comparisons
    results = await compare_all(screenshots)

    # Save results
    save_results(results)

    logger.info("\nComparison complete!")


if __name__ == "__main__":
    asyncio.run(main())
