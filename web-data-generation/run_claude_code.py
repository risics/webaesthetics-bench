import argparse
import json
import os
import sys
import time
import subprocess
import re
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
import secrets

from claude_code_request import call_claude_code_on_docker, call_claude_code_on_host

from utils import docker_available, image_exists, build_image, ensure_container, copy_claude_home_to_workspace, remove_container, compress_workspace_in_container, iter_jsonl, derive_output_path, write_result_line


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run tasks from a JSONL file by calling local Claude Code service"
    )
    parser.add_argument("--anthropic-base-url", required=True, help="Anthropic base URL to pass to service")
    parser.add_argument("--api-key", required=True, help="Anthropic API key to pass to service")
    parser.add_argument("--workspace-prefix", required=True, help="Workspace prefix directory; final path will be prefix/{task_id}")
    parser.add_argument("--model-key", required=True, help="Model key to pass to service")
    parser.add_argument("--test-file", required=True, help="Path to the input JSONL test file")
    parser.add_argument(
        "--output-file",
        default=None,
        help="Optional output JSONL path. If not set, will derive from test-file as <name>.results.jsonl",
    )
    parser.add_argument(
        "--use-docker",
        action="store_true",
        help="Run tasks inside Docker; image_name from dataset or default 'code-agent-default'"
    )
    parser.add_argument(
        "--default-image",
        default="code-agent-default",
        help="Default Docker image name to use if not specified in dataset",
    )
    parser.add_argument("--concurrency", type=int, default=1, help="Maximum number of tasks to run concurrently")
    parser.add_argument("--max-thinking-tokens", type=int, default=0, help="Maximum number of tokens to think, 0 means no think")
    parser.add_argument("--http-proxy", type=str, default="", help="HTTP proxy to use for cc requests")
    parser.add_argument("--no-proxy", type=str, default="", help="No proxy hosts, comma-separated")
    parser.add_argument("--cc-version", type=str, default="", help="Expected Claude Code version (e.g., 2.0.62)")
    return parser.parse_args()

def extract_version_number(version_string: str) -> str:
    """
    Extract version number from claude -v output.
    Examples:
        "v2.1.15" -> "2.1.15"
        "2.1.15 (Claude Code)" -> "2.1.15"
        "2.1.15" -> "2.1.15"
    """
    # Use regex to find version pattern like X.Y.Z
    match = re.search(r'(\d+\.\d+\.\d+)', version_string)
    if match:
        return match.group(1)
    return version_string.strip().replace("v", "")

def check_and_install_cc_version_on_docker(container_name: str, expected_version: str) -> Dict[str, Any]:
    """
    Check Claude Code version in Docker container and install if needed.
    Returns: {"success": bool, "error": str}
    """
    if not expected_version:
        return {"success": True, "error": ""}

    try:
        # Step 1: Check current version
        check_cmd = ["docker", "exec", container_name, "/bin/sh", "-lc", "claude -v"]
        result = subprocess.run(check_cmd, capture_output=True, text=True, timeout=30)

        if result.returncode != 0:
            return {"success": False, "error": f"Failed to check Claude Code version: {result.stderr}"}

        current_version = extract_version_number(result.stdout.strip())
        print(f"[INFO] Current Claude Code version in container: {current_version}, expected: {expected_version}")

        if current_version == expected_version:
            print(f"[INFO] Claude Code version matches expected version: {expected_version}")
            return {"success": True, "error": ""}

        # Step 2: Install expected version
        print(f"[INFO] Installing Claude Code version {expected_version}...")
        install_cmd = [
            "docker", "exec", container_name, "/bin/sh", "-lc",
            f"npm install -g @anthropic-ai/claude-code@{expected_version}"
        ]
        result = subprocess.run(install_cmd, capture_output=True, text=True, timeout=300)

        if result.returncode != 0:
            return {"success": False, "error": f"Failed to install Claude Code version {expected_version}: {result.stderr}"}

        print(f"[INFO] Successfully installed Claude Code version {expected_version}")

        # Step 3: Verify installation
        verify_cmd = ["docker", "exec", container_name, "/bin/sh", "-lc", "claude -v"]
        result = subprocess.run(verify_cmd, capture_output=True, text=True, timeout=30)

        if result.returncode != 0:
            return {"success": False, "error": f"Failed to verify Claude Code version after installation: {result.stderr}"}

        new_version = extract_version_number(result.stdout.strip())
        print(f"[INFO] Verified Claude Code version after installation: {new_version}")

        if new_version != expected_version:
            return {"success": False, "error": f"Version mismatch after installation. Expected: {expected_version}, Got: {new_version}"}

        return {"success": True, "error": ""}

    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Timeout while checking or installing Claude Code version"}
    except Exception as e:
        return {"success": False, "error": f"Error checking/installing Claude Code version: {str(e)}"}

def check_and_install_cc_version_on_host(expected_version: str) -> Dict[str, Any]:
    """
    Check Claude Code version on host and install if needed.
    Returns: {"success": bool, "error": str}
    """
    if not expected_version:
        return {"success": True, "error": ""}

    try:
        # Step 1: Check current version
        result = subprocess.run(["claude", "-v"], capture_output=True, text=True, timeout=30)

        if result.returncode != 0:
            return {"success": False, "error": f"Failed to check Claude Code version: {result.stderr}"}

        current_version = extract_version_number(result.stdout.strip())
        print(f"[INFO] Current Claude Code version on host: {current_version}, expected: {expected_version}")

        if current_version == expected_version:
            print(f"[INFO] Claude Code version matches expected version: {expected_version}")
            return {"success": True, "error": ""}

        # Step 2: Install expected version
        print(f"[INFO] Installing Claude Code version {expected_version}...")
        result = subprocess.run(
            f"npm install -g @anthropic-ai/claude-code@{expected_version}",
            shell=True,
            capture_output=True,
            text=True,
            timeout=300
        )

        if result.returncode != 0:
            return {"success": False, "error": f"Failed to install Claude Code version {expected_version}: {result.stderr}"}

        print(f"[INFO] Successfully installed Claude Code version {expected_version}")

        # Step 3: Verify installation
        result = subprocess.run(["claude", "-v"], capture_output=True, text=True, timeout=30)

        if result.returncode != 0:
            return {"success": False, "error": f"Failed to verify Claude Code version after installation: {result.stderr}"}

        new_version = extract_version_number(result.stdout.strip())
        print(f"[INFO] Verified Claude Code version after installation: {new_version}")

        if new_version != expected_version:
            return {"success": False, "error": f"Version mismatch after installation. Expected: {expected_version}, Got: {new_version}"}

        return {"success": True, "error": ""}

    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Timeout while checking or installing Claude Code version"}
    except Exception as e:
        return {"success": False, "error": f"Error checking/installing Claude Code version: {str(e)}"}

def run_task(obj: Dict[str, Any], args: argparse.Namespace) -> Dict[str, Any]:
    line_no = obj.get("_line_number")
    task_id = str(obj.get("task_id") or "").strip()
    prompt = obj.get("task_description")
    # prompt = prompt + "\n\n将你的代码写入到/workspace目录下。"
    workspace_path = os.path.join(args.workspace_prefix, task_id)
    os.makedirs(workspace_path, exist_ok=True)
    try:
        os.chmod(workspace_path, 0o777) # 确保目录可写
    except Exception:
        pass
    image_name = str(obj.get("image_name") or args.default_image) if args.use_docker else None

    random_str = secrets.token_hex(4)
    container_name = (f"{task_id}-{args.model_key}-{random_str}" if args.use_docker else None)
    started_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    t0 = time.time()
    if args.use_docker:
        if not docker_available():
            service_result = {"is_error": True, "error": "docker CLI not found"}
        else:
            image_name = str(obj.get("image_name") or args.default_image)
            container_name = f"{task_id}-{args.model_key}-{random_str}"
            ok_image = image_exists(image_name) or build_image(image_name)
            if not ok_image:
                service_result = {"is_error": True, "error": f"docker build failed for {image_name}"}
                print(f"Error: image not found, service_result={service_result}")
            else:
                print(f"Info: image {image_name} exists.")
                retry_count = 0
                max_retry = 4
                while retry_count < max_retry:
                    retry_count += 1
                    ok_container = ensure_container(container_name, image_name, workspace_path)
                    if not ok_container:
                        service_result = {"is_error": True, "error": f"docker run failed for {container_name}"}
                        print(f"Error: container not found, service_result={service_result}")
                    else:
                        print(f"Info: container {container_name} exists.")
                        # Check and install Claude Code version if needed
                        if args.cc_version:
                            version_result = check_and_install_cc_version_on_docker(container_name, args.cc_version)
                            if not version_result["success"]:
                                service_result = {"is_error": True, "error": f"Claude Code version check/install failed: {version_result['error']}"}
                                print(f"Error: {service_result['error']}")
                                continue
                        try:
                            service_result = call_claude_code_on_docker(
                                anthropic_base_url=args.anthropic_base_url,
                                api_key=args.api_key,
                                prompt=prompt,
                                workspace_path="/workspace",
                                model_key=args.model_key,
                                container_name=container_name,
                                max_thinking_tokens=args.max_thinking_tokens,
                                http_proxy=args.http_proxy,
                                no_proxy=args.no_proxy,
                            )
                            # 检查 /workspace 中有文件
                            check_workspace_cmd = "ls -A /workspace | wc -l"
                            check_result = subprocess.run(
                                ["docker", "exec", container_name, "/bin/sh", "-c", check_workspace_cmd],
                                capture_output=True, text=True
                            )
                            if check_result.returncode != 0 or not check_result.stdout.strip() or int(check_result.stdout.strip()) == 0:
                                service_result = {"is_error": True, "error": f"workspace in container is empty"}
                                print(f"Warning: workspace in container is empty, service_result={service_result}, retry_count={retry_count}")
                                continue
                            else:
                                # 压缩 /workspace 到 /temp_output/workspace.tar.gz
                                compress_success = compress_workspace_in_container(container_name)
                                if not compress_success:
                                    service_result = {"is_error": True, "error": "Failed to compress workspace"}
                                    print(f"Warning: Failed to compress workspace, retry_count={retry_count}")
                                    continue
                                # 复制 .claude 到 /temp_output/.claude_generate
                                copy_claude_home_to_workspace(container_name)
                                break
                        finally:
                            remove_container(container_name)
    else:
        # Check and install Claude Code version on host if needed
        if args.cc_version:
            version_result = check_and_install_cc_version_on_host(args.cc_version)
            if not version_result["success"]:
                service_result = {"is_error": True, "error": f"Claude Code version check/install failed: {version_result['error']}"}
                print(f"Error: {service_result['error']}")
            else:
                service_result = call_claude_code_on_host(
                    anthropic_base_url=args.anthropic_base_url,
                    api_key=args.api_key,
                    prompt=prompt,
                    workspace_path=workspace_path,
                    model_key=args.model_key,
                    max_thinking_tokens=args.max_thinking_tokens,
                    http_proxy=args.http_proxy,
                    no_proxy=args.no_proxy,
                )
        else:
            service_result = call_claude_code_on_host(
                anthropic_base_url=args.anthropic_base_url,
                api_key=args.api_key,
                prompt=prompt,
                workspace_path=workspace_path,
                model_key=args.model_key,
                max_thinking_tokens=args.max_thinking_tokens,
                http_proxy=args.http_proxy,
                no_proxy=args.no_proxy,
            )
    duration_ms = int((time.time() - t0) * 1000)
    finished_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    is_error = bool(service_result.get("is_error"))
    stdout = service_result.get("stdout")
    error_detail = service_result.get("error")
    extra = {"container_name": container_name, "image_name": image_name} if args.use_docker else {}
    record = {
        "status": "error" if is_error else "ok",
        "task_id": task_id,
        "prompt": prompt,
        "workspace_path": workspace_path,
        "anthropic_base_url": args.anthropic_base_url,
        "model_key": args.model_key,
        "stdout": stdout,
        "error": error_detail,
        "duration_ms": duration_ms,
        "started_at": started_at,
        "finished_at": finished_at,
        "test_file_path": args.test_file,
        **extra,
    }
    return {"record": record, "is_error": is_error, "line_no": line_no, "task_id": task_id, "duration_ms": duration_ms, "error_detail": error_detail}

def main() -> int:
    args = parse_args()
    if not os.path.isfile(args.test_file):
        print(f"[ERROR] test-file not found: {args.test_file}")
        return 2
    output_path = derive_output_path(args.test_file, args.output_file)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    print(f"[INFO] Reading tests from: {args.test_file}")
    print(f"[INFO] Writing results to: {output_path}")
    total = 0
    succeeded = 0
    failed = 0
    futures = []
    with ThreadPoolExecutor(max_workers=max(1, int(args.concurrency))) as executor:
        for obj in iter_jsonl(args.test_file):
            total += 1
            line_no = obj.get("_line_number")
            if obj.get("_parse_error"):
                record = {
                    "status": "error",
                    "error": obj["_parse_error"],
                    "test_file_path": args.test_file,
                    "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
                }
                write_result_line(output_path, record)
                failed += 1
                print(f"[WARN] Line {line_no}: invalid JSON; recorded error result")
                continue
            futures.append(executor.submit(run_task, obj, args))
        for future in as_completed(futures):
            res = future.result()
            record = res["record"]
            write_result_line(output_path, record)
            if res["is_error"]:
                failed += 1
                print(f"[ERROR] Line {res['line_no']} (task_id={res['task_id']}) failed: {res['error_detail']}")
            else:
                succeeded += 1
                print(f"[INFO] Line {res['line_no']} (task_id={res['task_id']}) succeeded in {res['duration_ms']}ms")
    print(f"[SUMMARY] total={total}, ok={succeeded}, error={failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
