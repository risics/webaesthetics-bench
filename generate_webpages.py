#!/usr/bin/env python3
"""
Generate webpages using different LLM models via Claude Code in Docker.
Uses Docker to isolate Claude Code execution, avoiding impact on local environment.

Supports two types of models:
- Anthropic format: Direct connection to API gateway (no proxy needed)
- OpenAI format: Requires llm-proxy to convert to Anthropic format
"""
import subprocess
import os
import json
import time
import sys
import shutil
import tarfile
import secrets
import urllib.request
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging

# Add web-data-generation to path
sys.path.insert(0, str(Path(__file__).parent / "web-data-generation"))

from claude_code_request import call_claude_code_on_docker
from utils import docker_available, image_exists, ensure_container, copy_claude_home_to_workspace, remove_container, compress_workspace_in_container

from config import (
    MODELS, WEBPAGES_DIR, GENERATION_TIMEOUT,
    PROMPT_DATA_FILE, OUTPUT_DIR
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Docker image for Claude Code
DEFAULT_DOCKER_IMAGE = "code-agent-default:v0.1"


def load_prompts(prompt_file: Path) -> Dict[str, dict]:
    """Load prompts from JSON or JSONL file."""
    if not prompt_file.exists():
        logger.error(f"Prompt file not found: {prompt_file}")
        return {}

    with open(prompt_file, "r", encoding="utf-8") as f:
        if prompt_file.suffix == ".jsonl":
            data = {}
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    item = json.loads(line)
                    task_id = item.get("task_id", f"task_{len(data)}")
                    data[task_id] = item
            return data
        else:
            return json.load(f)


def extract_workspace_from_container(container_name: str, workspace_path: Path) -> bool:
    """Extract workspace.tar.gz from container to local path."""
    try:
        # The container has workspace compressed to /temp_output/workspace.tar.gz
        # And /temp_output is mapped to workspace_path/project_files
        project_files_dir = workspace_path / "project_files"
        tar_file = project_files_dir / "workspace.tar.gz"

        if not tar_file.exists():
            logger.warning(f"workspace.tar.gz not found at {tar_file}")
            return False

        # Extract to workspace directory
        with tarfile.open(tar_file, "r:gz") as tar:
            tar.extractall(workspace_path)

        logger.info(f"Extracted workspace to {workspace_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to extract workspace: {e}")
        return False


def generate_webpage_docker(
    model_key: str,
    task_id: str,
    prompt: str,
    model_configs: Dict = None,
    docker_image: str = None,
    webpages_dir: Path = None
) -> dict:
    """
    Generate webpage code using Claude Code in Docker container.

    Args:
        model_key: Model identifier
        task_id: Task identifier
        prompt: Generation prompt
        model_configs: Model configurations
        docker_image: Docker image to use
        webpages_dir: Output directory for generated webpages (defaults to WEBPAGES_DIR)

    Returns:
        Result dict with status, files, etc.
    """
    if model_configs is None:
        model_configs = MODELS
    if docker_image is None:
        docker_image = DEFAULT_DOCKER_IMAGE
    if webpages_dir is None:
        webpages_dir = WEBPAGES_DIR

    model_config = model_configs.get(model_key)
    if not model_config:
        return {
            "status": "error",
            "model": model_key,
            "task_id": task_id,
            "error": f"Unknown model: {model_key}"
        }

    # Create workspace directory
    workspace = webpages_dir / task_id / model_key
    workspace.mkdir(parents=True, exist_ok=True)

    # Clear existing files (except project_files which is created by ensure_container)
    for f in workspace.iterdir():
        if f.name != "project_files":
            if f.is_file():
                f.unlink()
            elif f.is_dir():
                shutil.rmtree(f)

    # Docker container name
    random_str = secrets.token_hex(4)
    container_name = f"{task_id}-{model_key}-{random_str}"

    # Determine API URL and key based on model format
    model_format = model_config.get("format", "openai")

    if model_format == "anthropic":
        # Direct connection to API gateway (accessible from Docker)
        anthropic_base_url = model_config["base_url"]
        api_key = model_config.get("api_key", "")
    else:
        # OpenAI format - use llm-proxy
        # macOS: connect via host.docker.internal; Linux rootless: connect via container name on bench-net
        import platform
        base_url = model_config["base_url"]
        port = int(base_url.split(":")[-1])
        if platform.system() == "Linux":
            proxy_host = f"llm-proxy-{model_key.replace(chr(46), chr(45))}"
        else:
            proxy_host = "host.docker.internal"
        anthropic_base_url = f"http://{proxy_host}:{port}"
        api_key = "any-key"  # Key is in llm-proxy config

    start_time = time.time()
    logger.info(f"Starting: {task_id} - {model_key} (Docker, {model_format} format)")

    try:
        # Ensure container is running
        if not ensure_container(container_name, docker_image, str(workspace)):
            return {
                "status": "error",
                "model": model_key,
                "task_id": task_id,
                "error": "Failed to start Docker container"
            }

        logger.info(f"Container {container_name} started")

        # Prepend format constraint to ensure single-file HTML output
        CONSTRAINT = (
            "IMPORTANT OUTPUT CONSTRAINT: You must produce a single self-contained file named "
            "index.html. All CSS and JavaScript must be inline inside that file. "
            "Do NOT use npm, package.json, node_modules, or any build tools. "
            "Do NOT run npm install, yarn, or any package manager. "
            "Do NOT create any files other than index.html. "
            "External CDN links (e.g. <script src='https://...'>) are allowed, "
            "but there must be no local dependencies.\n\n"
            "TASK:\n"
        )
        constrained_prompt = CONSTRAINT + prompt

        # Call Claude Code in Docker
        service_result = call_claude_code_on_docker(
            anthropic_base_url=anthropic_base_url,
            api_key=api_key,
            prompt=constrained_prompt,
            workspace_path="/workspace",
            model_key=model_config["model_name"],
            container_name=container_name,
            max_thinking_tokens=0,
            timeout=GENERATION_TIMEOUT,
        )

        if service_result.get("is_error"):
            return {
                "status": "error",
                "model": model_key,
                "task_id": task_id,
                "error": service_result.get("error", "Unknown error"),
                "stdout": service_result.get("stdout", ""),
                "stderr": service_result.get("stderr", ""),
                "duration_s": round(time.time() - start_time, 1)
            }

        # Compress workspace in container
        if not compress_workspace_in_container(container_name):
            return {
                "status": "error",
                "model": model_key,
                "task_id": task_id,
                "error": "Failed to compress workspace",
                "duration_s": round(time.time() - start_time, 1)
            }

        # Copy .claude directory
        copy_claude_home_to_workspace(container_name)

    finally:
        # Always remove container
        remove_container(container_name)

    # Extract workspace from tar.gz
    if not extract_workspace_from_container(container_name, workspace):
        logger.error(f"Failed to extract workspace for task={task_id} model={model_key}, workspace may be empty")

    duration = time.time() - start_time

    # Count generated files
    files = [f for f in workspace.glob("**/*") if f.is_file() and "project_files" not in str(f)]
    total_size = sum(f.stat().st_size for f in files) if files else 0

    # Find main HTML file
    html_files = [f for f in files if f.suffix.lower() == ".html"]
    main_html = None
    if html_files:
        for hf in html_files:
            if hf.name.lower() == "index.html":
                main_html = str(hf)
                break
        if not main_html:
            main_html = str(html_files[0])

    logger.info(f"Completed: {task_id} - {model_key} ({duration:.1f}s, {len(files)} files)")

    return {
        "status": "success",
        "model": model_key,
        "task_id": task_id,
        "duration_s": round(duration, 1),
        "files_count": len(files),
        "total_size_kb": round(total_size / 1024, 1),
        "main_html": main_html,
        "workspace": str(workspace),
        "files": [str(f.relative_to(workspace)) for f in files],
        "stdout": service_result.get("stdout", "")[:2000],
    }


def check_docker():
    """Check if Docker is available and image exists."""
    if not docker_available():
        logger.error("Docker CLI not found. Please install Docker.")
        return False

    # Check if Docker is running
    result = subprocess.run(["docker", "info"], capture_output=True, text=True)
    if result.returncode != 0:
        logger.error("Docker is not running. Please start Docker Desktop.")
        return False

    logger.info("Docker is available")

    # Check image
    if not image_exists(DEFAULT_DOCKER_IMAGE):
        logger.warning(f"Docker image {DEFAULT_DOCKER_IMAGE} not found.")
        logger.info("Building image from web-data-generation/Dockerfile...")
        dockerfile_dir = Path(__file__).parent / "web-data-generation"
        result = subprocess.run(
            ["docker", "build", "-t", DEFAULT_DOCKER_IMAGE, "-f", str(dockerfile_dir / "Dockerfile"), str(dockerfile_dir)],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            logger.error(f"Failed to build Docker image: {result.stderr}")
            return False
        logger.info(f"Docker image {DEFAULT_DOCKER_IMAGE} built successfully")

    return True


def check_anthropic_model(model_key: str, config: Dict) -> bool:
    """Check if Anthropic format model is accessible."""
    import requests

    url = f"{config['base_url']}/v1/messages"
    headers = {
        "x-api-key": config.get("api_key", ""),
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }
    payload = {
        "model": config["model_name"],
        "max_tokens": 10,
        "messages": [{"role": "user", "content": "hi"}]
    }

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=30)
        if resp.status_code == 200:
            logger.info(f"[OK] {model_key} (anthropic format, direct)")
            return True
        else:
            logger.warning(f"[FAIL] {model_key}: {resp.status_code}")
            return False
    except Exception as e:
        logger.warning(f"[FAIL] {model_key}: {e}")
        return False


def check_proxy_service(model_key: str, config: Dict) -> bool:
    """Check if llm-proxy service is running for OpenAI format model."""
    base_url = config["base_url"]
    url = f"{base_url}/health"

    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            if resp.status == 200:
                port = int(base_url.split(":")[-1])
                logger.info(f"[OK] {model_key} (openai format, proxy port {port})")
                return True
            else:
                logger.warning(f"[FAIL] {model_key} service returned {resp.status}")
                return False
    except Exception as e:
        logger.warning(f"[FAIL] {model_key} proxy unavailable: {e}")
        return False


def check_model_services(model_configs: Dict = None) -> Dict[str, bool]:
    """
    Check availability of all configured models.
    Returns dict of model_key -> available (bool).
    """
    if model_configs is None:
        model_configs = MODELS

    available = {}

    logger.info("Checking Anthropic format models (direct API)...")
    for model_key, config in model_configs.items():
        if config.get("format") == "anthropic":
            available[model_key] = check_anthropic_model(model_key, config)

    logger.info("Checking OpenAI format models (via llm-proxy)...")
    for model_key, config in model_configs.items():
        if config.get("format", "openai") == "openai":
            available[model_key] = check_proxy_service(model_key, config)

    return available


# Keep old function for compatibility
def check_proxy_services(model_configs: Dict = None) -> Dict[str, int]:
    """
    Check if LLM proxy services are running (legacy function).
    Returns dict of model_key -> port for running services.
    """
    if model_configs is None:
        model_configs = MODELS

    running = {}
    for model_key, config in model_configs.items():
        # Only check OpenAI format models that use proxy
        if config.get("format", "openai") != "openai":
            continue

        base_url = config["base_url"]
        port = int(base_url.split(":")[-1])
        url = f"{base_url}/health"
        try:
            with urllib.request.urlopen(url, timeout=5) as resp:
                if resp.status == 200:
                    logger.info(f"[OK] {model_key} service at port {port}")
                    running[model_key] = port
                else:
                    logger.warning(f"[FAIL] {model_key} service returned {resp.status}")
        except Exception as e:
            logger.warning(f"[FAIL] {model_key} service unavailable: {e}")

    return running


def generate_all(
    prompt_data: Dict[str, dict],
    model_keys: List[str] = None,
    task_ids: List[str] = None,
    max_workers: int = 2,
    webpages_dir: Path = None
) -> List[dict]:
    """Generate webpages for all tasks and models."""
    if model_keys is None:
        model_keys = list(MODELS.keys())
    if task_ids is None:
        task_ids = list(prompt_data.keys())
    if webpages_dir is None:
        webpages_dir = WEBPAGES_DIR

    # Check only the model services that are actually needed
    requested_configs = {k: v for k, v in MODELS.items() if k in model_keys}
    model_availability = check_model_services(requested_configs)

    # Filter to only available models
    available_models = [m for m in model_keys if model_availability.get(m, False)]

    if not available_models:
        logger.error("No models available")
        return []

    logger.info(f"Available models: {available_models}")

    webpages_dir.mkdir(parents=True, exist_ok=True)

    results = []

    # Build all (task, model) jobs upfront for true concurrency
    all_jobs = []
    for task_id in task_ids:
        if task_id not in prompt_data:
            logger.warning(f"Task {task_id} not found in prompt data")
            continue
        task_info = prompt_data[task_id]
        prompt = task_info.get("prompt") or task_info.get("task_description", "")
        if not prompt:
            logger.warning(f"No prompt for task {task_id}")
            continue
        for model_key in available_models:
            all_jobs.append((task_id, model_key, prompt))

    total = len(all_jobs)
    logger.info(f"Submitting {total} jobs (tasks x models) with max_workers={max_workers}")

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(
                generate_webpage_docker,
                model_key,
                task_id,
                prompt,
                webpages_dir=webpages_dir
            ): (task_id, model_key)
            for task_id, model_key, prompt in all_jobs
        }

        done = 0
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            done += 1
            logger.info(f"Progress: {done}/{total} | {result['task_id']} - {result['model']} [{result['status']}]")

    return results


def main():
    """Main entry point."""
    logger.info("=" * 60)
    logger.info("Webpage Generation (Docker Mode)")
    logger.info("=" * 60)

    # Check Docker
    logger.info("\nChecking Docker...")
    if not check_docker():
        return

    # Check model services
    logger.info("\nChecking model services...")
    availability = check_model_services()

    available_count = sum(1 for v in availability.values() if v)
    if available_count == 0:
        logger.error("\nNo models available. Please:")
        logger.info("  - For Anthropic models: Check API key and network")
        logger.info("  - For OpenAI models: Start llm-proxy services")
        return

    # Load prompts
    logger.info(f"\nLoading prompts from: {PROMPT_DATA_FILE}")
    prompt_data = load_prompts(PROMPT_DATA_FILE)
    if not prompt_data:
        logger.error("No prompts loaded")
        return

    logger.info(f"Loaded {len(prompt_data)} tasks")

    # Generate webpages
    results = generate_all(prompt_data)

    # Save results
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results_file = OUTPUT_DIR / f"generation_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # Print summary
    logger.info("\n" + "=" * 60)
    logger.info("Generation Summary")
    logger.info("=" * 60)

    success = sum(1 for r in results if r["status"] == "success")
    error = sum(1 for r in results if r["status"] == "error")

    logger.info(f"Success: {success}, Error: {error}")
    logger.info(f"Results saved to: {results_file}")
    logger.info(f"Generated webpages in: {WEBPAGES_DIR}")


if __name__ == "__main__":
    main()
