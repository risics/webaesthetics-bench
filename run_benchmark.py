#!/usr/bin/env python3
"""
Main entry point for webpage aesthetics benchmark.
Orchestrates the full pipeline: generate → screenshot → compare → ELO ranking
"""
import argparse
import asyncio
import json
import sys
from pathlib import Path
from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

from config import (
    OUTPUT_DIR, WEBPAGES_DIR, SCREENSHOTS_DIR, RESULTS_DIR,
    PROMPT_DATA_FILE, MODELS
)

RUNS_DIR = OUTPUT_DIR / "runs"


def parse_task_ids(args):
    """Parse task IDs from --tasks or --tasks-file."""
    if getattr(args, "tasks", None):
        return args.tasks.split(",")
    if getattr(args, "tasks_file", None):
        with open(args.tasks_file) as f:
            data = json.load(f)
        return [t["id"] for t in data["tasks"]]
    return None


def resolve_run_dirs(args):
    """Resolve effective webpages/screenshots/results dirs, respecting --run-id."""
    run_id = getattr(args, "run_id", None)
    if run_id:
        base = RUNS_DIR / run_id
        webpages = Path(args.webpages) if args.webpages else base / "webpages"
        screenshots = Path(args.screenshots) if args.screenshots else base / "screenshots"
        results = Path(args.results) if args.results else base / "results"
    else:
        webpages = Path(args.webpages) if args.webpages else WEBPAGES_DIR
        screenshots = Path(args.screenshots) if args.screenshots else SCREENSHOTS_DIR
        results = Path(args.results) if args.results else RESULTS_DIR
    return webpages, screenshots, results


def run_generate(args):
    """Run webpage generation step"""
    from generate_webpages import (
        load_prompts, generate_all, check_proxy_services, check_docker
    )

    logger.info("=" * 60)
    logger.info("Step 1: Generate Webpages (Docker Mode)")
    logger.info("=" * 60)

    # Parse model keys
    model_keys = args.models.split(",") if args.models else None

    # Parse task IDs
    task_ids = parse_task_ids(args)

    # Check Docker
    logger.info("Checking Docker...")
    if not check_docker():
        logger.error("Docker not available")
        return False

    # Check proxy services
    if not args.skip_check:
        logger.info("Checking proxy services...")
        running = check_proxy_services()
        if not running:
            logger.error("Proxy services not available")
            return False

    # Load prompts
    prompt_file = Path(args.prompts) if args.prompts else PROMPT_DATA_FILE
    logger.info(f"Loading prompts from: {prompt_file}")
    prompt_data = load_prompts(prompt_file)

    if not prompt_data:
        logger.error("No prompts loaded")
        return False

    # Filter tasks if specified
    if task_ids:
        prompt_data = {k: v for k, v in prompt_data.items() if k in task_ids}

    # Limit number of tasks if specified
    if getattr(args, 'limit', None):
        keys = list(prompt_data.keys())[:args.limit]
        prompt_data = {k: prompt_data[k] for k in keys}

    logger.info(f"Tasks to process: {len(prompt_data)}")
    logger.info(f"Models: {model_keys or list(MODELS.keys())}")

    # Resolve output directories
    webpages_dir, _, _ = resolve_run_dirs(args)

    # Run generation (Docker mode, no need to backup/restore Claude settings)
    results = generate_all(prompt_data, model_keys, task_ids, max_workers=args.workers, webpages_dir=webpages_dir)

    # Save results
    webpages_dir.mkdir(parents=True, exist_ok=True)
    results_file = webpages_dir.parent / f"generation_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    success = sum(1 for r in results if r["status"] == "success")
    logger.info(f"Generation complete: {success}/{len(results)} successful")
    logger.info(f"Results saved to: {results_file}")

    return success > 0


def parse_models(args):
    """Parse model keys from --models argument."""
    models_str = getattr(args, "models", None)
    if models_str:
        return set(m.strip() for m in models_str.split(",") if m.strip())
    return None


def run_screenshot(args):
    """Run screenshot step"""
    from screenshot_local import scan_webpages, screenshot_all

    logger.info("=" * 60)
    logger.info("Step 2: Take Screenshots")
    logger.info("=" * 60)

    # Parse task IDs filter
    task_ids = set(parse_task_ids(args) or []) or None
    model_keys = parse_models(args)

    # Resolve directories
    webpages_dir, screenshots_dir, _ = resolve_run_dirs(args)
    logger.info(f"Scanning webpages in: {webpages_dir}")

    webpages = scan_webpages(webpages_dir)
    if not webpages:
        logger.error("No webpages found")
        return False

    # Filter by task IDs if specified
    if task_ids:
        webpages = {k: v for k, v in webpages.items() if k in task_ids}
        logger.info(f"Filtered to {len(task_ids)} tasks: {sorted(task_ids)}")

    # Filter by model keys if specified
    if model_keys:
        webpages = {k: {m: p for m, p in v.items() if m in model_keys} for k, v in webpages.items()}
        webpages = {k: v for k, v in webpages.items() if v}
        logger.info(f"Filtered to models: {sorted(model_keys)}")

    task_count = len(webpages)
    model_count = sum(len(m) for m in webpages.values())
    logger.info(f"Found {task_count} tasks, {model_count} webpages")

    # Run screenshots
    results = asyncio.run(screenshot_all(webpages, screenshots_dir, args.concurrent))

    # Save results
    results_file = screenshots_dir / "screenshot_results.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    success_count = sum(1 for models in results.values() for path in models.values() if path)
    logger.info(f"Screenshot complete: {success_count}/{model_count}")

    return success_count > 0


def run_compare(args):
    """Run comparison step"""
    from compare_aesthetics import scan_screenshots, compare_all, save_results

    logger.info("=" * 60)
    logger.info("Step 3: Pairwise Comparison")
    logger.info("=" * 60)

    # Parse task IDs filter
    task_ids = set(parse_task_ids(args) or []) or None
    model_keys = parse_models(args)

    # Resolve directories
    _, screenshots_dir, results_dir = resolve_run_dirs(args)
    logger.info(f"Scanning screenshots in: {screenshots_dir}")

    screenshots = scan_screenshots(screenshots_dir)
    if not screenshots:
        logger.error("No screenshots found")
        return False

    # Filter by task IDs if specified
    if task_ids:
        screenshots = {k: v for k, v in screenshots.items() if k in task_ids}
        logger.info(f"Filtered to {len(task_ids)} tasks: {sorted(task_ids)}")

    # Filter by model keys if specified
    if model_keys:
        screenshots = {k: {m: p for m, p in v.items() if m in model_keys} for k, v in screenshots.items()}
        screenshots = {k: v for k, v in screenshots.items() if v}
        logger.info(f"Filtered to models: {sorted(model_keys)}")

    task_count = len(screenshots)
    model_set = set()
    for models in screenshots.values():
        model_set.update(models.keys())

    logger.info(f"Found {task_count} tasks, {len(model_set)} models")

    # Run comparisons
    do_swap = not args.no_swap
    anchor_model = getattr(args, "anchor_model", None)
    if anchor_model:
        logger.info(f"Anchor model: only comparing pairs involving '{anchor_model}'")
    existing_results_path = Path(args.existing_results) if getattr(args, "existing_results", None) else None
    results = asyncio.run(compare_all(screenshots, do_swap, anchor_model=anchor_model, existing_results_path=existing_results_path))

    # Save results
    save_results(results, results_dir)

    success = sum(1 for r in results if r.get("status") == "success")
    logger.info(f"Comparison complete: {success}/{len(results)} successful")

    return success > 0


def run_elo(args):
    """Run Bradley-Terry ranking step"""
    from bt_calculator import (
        find_latest_results, calculate_elo_from_file, load_comparison_results,
        print_rankings, save_rankings
    )

    logger.info("=" * 60)
    logger.info("Step 4: Bradley-Terry Ranking")
    logger.info("=" * 60)

    # Parse task IDs filter
    task_ids = set(parse_task_ids(args) or []) or None
    model_keys = parse_models(args)

    # Resolve directories
    _, _, results_dir = resolve_run_dirs(args)

    comparison_file = getattr(args, 'comparison_file', None)
    if comparison_file:
        results_file = Path(comparison_file)
    else:
        results_file = find_latest_results(results_dir)

    if not results_file or not results_file.exists():
        logger.error(f"No comparison results found in {results_dir}")
        return False

    logger.info(f"Using results: {results_file}")

    # If task/model filtering requested, write a filtered temp file
    no_swap = getattr(args, 'no_swap', False)
    if task_ids or model_keys:
        import tempfile
        records = load_comparison_results(results_file)
        filtered = records
        if task_ids:
            filtered = [r for r in filtered if r.get("task_id") in task_ids]
            logger.info(f"Filtered to {len(task_ids)} tasks: {len(filtered)}/{len(records)} records")
        if model_keys:
            filtered = [r for r in filtered if r.get("model_a") in model_keys and r.get("model_b") in model_keys]
            logger.info(f"Filtered to models {sorted(model_keys)}: {len(filtered)} records")
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False, encoding="utf-8") as tf:
            json.dump(filtered, tf, ensure_ascii=False)
            temp_path = Path(tf.name)
        calculator = calculate_elo_from_file(temp_path, use_both_directions=not no_swap)
        temp_path.unlink(missing_ok=True)
    else:
        calculator = calculate_elo_from_file(results_file, use_both_directions=not no_swap)

    if not calculator.ratings:
        logger.error("No valid comparisons found")
        return False

    # Print and save rankings
    print_rankings(calculator)
    save_rankings(calculator, results_dir)

    return True


def run_all(args):
    """Run full pipeline"""
    logger.info("=" * 60)
    logger.info("Webpage Aesthetics Benchmark - Full Pipeline")
    logger.info("=" * 60)

    steps = [
        ("generate", run_generate),
        ("screenshot", run_screenshot),
        ("compare", run_compare),
        ("elo", run_elo)
    ]

    # Determine which steps to run
    start_step = args.start_from or "generate"
    step_names = [s[0] for s in steps]

    if start_step not in step_names:
        logger.error(f"Unknown step: {start_step}")
        return False

    start_idx = step_names.index(start_step)
    steps_to_run = steps[start_idx:]

    logger.info(f"Running steps: {[s[0] for s in steps_to_run]}")

    for step_name, step_func in steps_to_run:
        logger.info(f"\n>>> Running: {step_name}")
        try:
            success = step_func(args)
            if not success:
                logger.error(f"Step '{step_name}' failed")
                if not args.continue_on_error:
                    return False
        except Exception as e:
            logger.error(f"Step '{step_name}' raised exception: {e}")
            if not args.continue_on_error:
                raise

    logger.info("\n" + "=" * 60)
    logger.info("Pipeline Complete!")
    logger.info("=" * 60)
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Webpage Aesthetics Benchmark",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run full pipeline
  python run_benchmark.py all

  # Run specific steps
  python run_benchmark.py generate --models kimi-k2.5,glm5
  python run_benchmark.py screenshot
  python run_benchmark.py compare
  python run_benchmark.py elo

  # Resume from a specific step
  python run_benchmark.py all --start-from screenshot
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Common arguments
    common_parser = argparse.ArgumentParser(add_help=False)
    common_parser.add_argument("--run-id", help="Run identifier; outputs go to output/runs/<run-id>/")
    common_parser.add_argument("--webpages", help="Webpages directory")
    common_parser.add_argument("--screenshots", help="Screenshots directory")
    common_parser.add_argument("--results", help="Results directory")

    # Generate command
    gen_parser = subparsers.add_parser("generate", parents=[common_parser], help="Generate webpages")
    gen_parser.add_argument("--prompts", help="Prompts file path")
    gen_parser.add_argument("--models", help="Comma-separated model keys")
    gen_parser.add_argument("--tasks", help="Comma-separated task IDs")
    gen_parser.add_argument("--tasks-file", help="JSON file with task list (e.g. data/selected_tasks_60.json)")
    gen_parser.add_argument("--limit", type=int, help="Limit number of tasks (takes first N)")
    gen_parser.add_argument("--workers", type=int, default=2, help="Parallel workers")
    gen_parser.add_argument("--skip-check", action="store_true", help="Skip proxy service check")

    # Screenshot command
    ss_parser = subparsers.add_parser("screenshot", parents=[common_parser], help="Take screenshots")
    ss_parser.add_argument("--concurrent", type=int, default=10, help="Max concurrent screenshots")
    ss_parser.add_argument("--tasks", help="Comma-separated task IDs to filter")
    ss_parser.add_argument("--tasks-file", help="JSON file with task list")
    ss_parser.add_argument("--models", help="Comma-separated model keys to filter")

    # Compare command
    cmp_parser = subparsers.add_parser("compare", parents=[common_parser], help="Run comparisons")
    cmp_parser.add_argument("--no-swap", action="store_true", help="Skip swapped comparisons")
    cmp_parser.add_argument("--tasks", help="Comma-separated task IDs to filter")
    cmp_parser.add_argument("--tasks-file", help="JSON file with task list")
    cmp_parser.add_argument("--models", help="Comma-separated model keys to filter")
    cmp_parser.add_argument("--anchor-model", help="Only generate pairs involving this model")
    cmp_parser.add_argument("--existing-results", help="Path to existing results JSON to skip already-done pairs")

    # ELO command
    elo_parser = subparsers.add_parser("elo", parents=[common_parser], help="Calculate ELO rankings")
    elo_parser.add_argument("--comparison-file", help="Specific comparison results file")
    elo_parser.add_argument("--no-swap", action="store_true", help="Don't use swapped results")
    elo_parser.add_argument("--tasks", help="Comma-separated task IDs to filter")
    elo_parser.add_argument("--tasks-file", help="JSON file with task list")
    elo_parser.add_argument("--models", help="Comma-separated model keys to filter")

    # All command (full pipeline)
    all_parser = subparsers.add_parser("all", parents=[common_parser], help="Run full pipeline")
    all_parser.add_argument("--prompts", help="Prompts file path")
    all_parser.add_argument("--models", help="Comma-separated model keys")
    all_parser.add_argument("--tasks", help="Comma-separated task IDs")
    all_parser.add_argument("--tasks-file", help="JSON file with task list (e.g. data/selected_tasks_60.json)")
    all_parser.add_argument("--limit", type=int, help="Limit number of tasks (takes first N)")
    all_parser.add_argument("--workers", type=int, default=2, help="Parallel workers for generation")
    all_parser.add_argument("--concurrent", type=int, default=10, help="Max concurrent screenshots")
    all_parser.add_argument("--skip-check", action="store_true", help="Skip proxy service check")
    all_parser.add_argument("--no-swap", action="store_true", help="Skip swapped comparisons")
    all_parser.add_argument("--start-from", choices=["generate", "screenshot", "compare", "elo"],
                           help="Start from specific step")
    all_parser.add_argument("--continue-on-error", action="store_true",
                           help="Continue to next step even if current step fails")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # Route to appropriate function
    if args.command == "generate":
        run_generate(args)
    elif args.command == "screenshot":
        run_screenshot(args)
    elif args.command == "compare":
        run_compare(args)
    elif args.command == "elo":
        run_elo(args)
    elif args.command == "all":
        run_all(args)


if __name__ == "__main__":
    main()
