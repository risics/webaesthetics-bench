#!/usr/bin/env python3
"""
Screenshot local HTML files using Playwright.
Based on screenshot_webpages_concurrent.py
"""
import json
import os
import sys
import subprocess
import asyncio
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from datetime import datetime
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Check and install playwright
def ensure_playwright():
    """Ensure playwright is installed"""
    try:
        import playwright
        return True
    except ImportError:
        logger.info("Installing playwright...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "playwright"])
        subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
        return True

ensure_playwright()

from playwright.async_api import async_playwright, Browser, TimeoutError as PlaywrightTimeoutError

from config import (
    WEBPAGES_DIR, SCREENSHOTS_DIR,
    VIEWPORT_WIDTH, VIEWPORT_HEIGHT,
    SCREENSHOT_TIMEOUT, MAX_SCREENSHOT_CONCURRENT
)


class ScreenshotStats:
    """Track screenshot statistics"""
    def __init__(self):
        self.total = 0
        self.success = 0
        self.failed = 0
        self.skipped = 0
        self.start_time = None

    def start(self, total: int):
        self.total = total
        self.start_time = time.time()

    def elapsed(self) -> float:
        return time.time() - self.start_time if self.start_time else 0


stats = ScreenshotStats()


async def take_screenshot(
    browser: Browser,
    html_path: Path,
    output_path: Path,
    task_id: str,
    model: str
) -> Tuple[str, str, bool]:
    """
    Take screenshot of a local HTML file.

    Args:
        browser: Playwright browser instance
        html_path: Path to local HTML file
        output_path: Path to save screenshot
        task_id: Task identifier
        model: Model name

    Returns:
        (model, html_path, success)
    """
    # Skip if screenshot already exists
    if output_path.exists():
        stats.skipped += 1
        return (model, str(html_path), True)

    if not html_path.exists():
        logger.warning(f"HTML file not found: {html_path}")
        stats.failed += 1
        return (model, str(html_path), False)

    context = None
    try:
        context = await browser.new_context(
            viewport={'width': VIEWPORT_WIDTH, 'height': VIEWPORT_HEIGHT},
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )
        page = await context.new_page()

        # Convert to file:// URL
        file_url = f"file://{html_path.absolute()}"

        # Navigate to page
        await page.goto(file_url, wait_until="domcontentloaded", timeout=SCREENSHOT_TIMEOUT)

        # Wait for network idle (with timeout)
        try:
            await page.wait_for_load_state('networkidle', timeout=10000)
        except:
            pass  # Continue even if network doesn't become idle

        # Handle lazy loading by scrolling
        page_height = await page.evaluate("""() => {
            const b = document.body;
            const d = document.documentElement;
            return (b && b.scrollHeight) || (d && d.scrollHeight) || window.innerHeight || 1080;
        }""")
        viewport_height = await page.evaluate("window.innerHeight")

        if page_height > viewport_height:
            # Scroll through the page to trigger lazy loading
            scroll_steps = max(3, int(page_height / viewport_height) + 1)
            scroll_distance = page_height / scroll_steps

            for i in range(scroll_steps):
                scroll_to = int((i + 1) * scroll_distance)
                await page.evaluate(f"document.documentElement.scrollTop = {scroll_to}")
                await asyncio.sleep(0.3)

            # Scroll back to top
            await page.evaluate("document.documentElement.scrollTop = 0")
            await asyncio.sleep(0.5)

        # Fix fixed/sticky elements so they don't repeat in full-page stitched screenshot.
        # Only convert fixed elements that are currently visible in the viewport;
        # elements intentionally hidden outside the viewport (e.g. off-screen mobile menus
        # with right:-100%) are left as-is so they don't get rendered into the screenshot.
        await page.evaluate("""() => {
            const vw = window.innerWidth;
            const vh = window.innerHeight;
            document.querySelectorAll('*').forEach(el => {
                const pos = window.getComputedStyle(el).position;
                if (pos === 'fixed') {
                    const r = el.getBoundingClientRect();
                    const visible = r.right > 0 && r.bottom > 0 && r.left < vw && r.top < vh;
                    if (visible) {
                        el.style.setProperty('position', 'absolute', 'important');
                    }
                } else if (pos === 'sticky') {
                    el.style.setProperty('position', 'relative', 'important');
                }
            });
        }""")

        # Take full page screenshot
        output_path.parent.mkdir(parents=True, exist_ok=True)
        await page.screenshot(
            path=str(output_path),
            full_page=True,
            animations='disabled',
            timeout=30000
        )

        stats.success += 1
        logger.info(f"Screenshot: {task_id}/{model}")
        return (model, str(html_path), True)

    except PlaywrightTimeoutError:
        stats.failed += 1
        logger.warning(f"Timeout: {task_id}/{model}")
        return (model, str(html_path), False)
    except Exception as e:
        stats.failed += 1
        logger.error(f"Error: {task_id}/{model} - {e}")
        return (model, str(html_path), False)
    finally:
        if context:
            await context.close()


async def screenshot_with_semaphore(
    semaphore: asyncio.Semaphore,
    browser: Browser,
    html_path: Path,
    output_path: Path,
    task_id: str,
    model: str
) -> Tuple[str, str, bool]:
    """Screenshot with concurrency control"""
    async with semaphore:
        return await take_screenshot(browser, html_path, output_path, task_id, model)


def find_main_html(workspace: Path) -> Optional[Path]:
    """Find the main HTML file in a workspace directory"""
    html_files = list(workspace.glob("**/*.html"))
    if not html_files:
        return None

    # Prefer index.html
    for hf in html_files:
        if hf.name.lower() == "index.html":
            return hf

    # Otherwise return first HTML file
    return html_files[0]


def scan_webpages(webpages_dir: Path) -> Dict[str, Dict[str, Path]]:
    """
    Scan webpages directory structure.

    Expected structure:
        webpages_dir/
            task_id_1/
                model_a/
                    index.html
                model_b/
                    index.html
            task_id_2/
                ...

    Returns:
        {task_id: {model: html_path, ...}, ...}
    """
    result = {}

    if not webpages_dir.exists():
        logger.error(f"Webpages directory not found: {webpages_dir}")
        return result

    for task_dir in webpages_dir.iterdir():
        if not task_dir.is_dir() or task_dir.name.startswith("."):
            continue

        task_id = task_dir.name
        result[task_id] = {}

        for model_dir in task_dir.iterdir():
            if not model_dir.is_dir() or model_dir.name.startswith("."):
                continue

            model = model_dir.name
            html_path = find_main_html(model_dir)

            if html_path:
                result[task_id][model] = html_path
            else:
                logger.warning(f"No HTML file found: {task_id}/{model}")

    return result


async def screenshot_all(
    webpages: Dict[str, Dict[str, Path]],
    screenshots_dir: Path = None,
    max_concurrent: int = None
) -> Dict[str, Dict[str, str]]:
    """
    Screenshot all webpages.

    Args:
        webpages: {task_id: {model: html_path, ...}, ...}
        screenshots_dir: Output directory for screenshots
        max_concurrent: Max concurrent screenshots

    Returns:
        {task_id: {model: screenshot_path, ...}, ...}
    """
    if screenshots_dir is None:
        screenshots_dir = SCREENSHOTS_DIR
    if max_concurrent is None:
        max_concurrent = MAX_SCREENSHOT_CONCURRENT

    screenshots_dir.mkdir(parents=True, exist_ok=True)

    # Count total tasks
    total = sum(len(models) for models in webpages.values())
    stats.start(total)

    logger.info(f"Taking {total} screenshots (max concurrent: {max_concurrent})")

    semaphore = asyncio.Semaphore(max_concurrent)
    results = {}

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        tasks = []
        task_info = []  # Track (task_id, model) for each task

        for task_id, models in webpages.items():
            results[task_id] = {}
            task_screenshot_dir = screenshots_dir / task_id
            task_screenshot_dir.mkdir(parents=True, exist_ok=True)

            for model, html_path in models.items():
                output_path = task_screenshot_dir / f"{model}.png"

                task = screenshot_with_semaphore(
                    semaphore, browser, html_path, output_path, task_id, model
                )
                tasks.append(task)
                task_info.append((task_id, model, output_path))

        # Execute all tasks
        task_results = await asyncio.gather(*tasks)

        # Map results back
        for (task_id, model, output_path), (_, _, success) in zip(task_info, task_results):
            if success and output_path.exists():
                results[task_id][model] = str(output_path)
            else:
                results[task_id][model] = None

        await browser.close()

    # Print stats
    logger.info(f"\nScreenshot Summary:")
    logger.info(f"  Success: {stats.success}")
    logger.info(f"  Failed: {stats.failed}")
    logger.info(f"  Skipped: {stats.skipped}")
    logger.info(f"  Time: {stats.elapsed():.1f}s")

    return results


async def main():
    """Main entry point"""
    logger.info("=" * 60)
    logger.info("Local HTML Screenshot Tool")
    logger.info("=" * 60)

    # Scan webpages
    logger.info(f"\nScanning webpages in: {WEBPAGES_DIR}")
    webpages = scan_webpages(WEBPAGES_DIR)

    if not webpages:
        logger.error("No webpages found")
        return

    task_count = len(webpages)
    model_count = sum(len(m) for m in webpages.values())
    logger.info(f"Found {task_count} tasks, {model_count} total webpages")

    # Take screenshots
    results = await screenshot_all(webpages)

    # Save results
    results_file = SCREENSHOTS_DIR / "screenshot_results.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    logger.info(f"\nResults saved to: {results_file}")
    logger.info(f"Screenshots saved in: {SCREENSHOTS_DIR}")


if __name__ == "__main__":
    asyncio.run(main())
