import os
import json
import subprocess
import shutil
from typing import Any, Dict, Iterable, Optional


def docker_available() -> bool:
    return shutil.which("docker") is not None


def image_exists(image_name: str) -> bool:
    p = subprocess.run(["docker", "image", "inspect", image_name], capture_output=True, text=True)
    return p.returncode == 0


def build_image(image_name: str) -> bool:
    base_dir = os.path.dirname(__file__)
    dockerfile_path = os.path.join(base_dir, "Dockerfile")
    p = subprocess.run(["docker", "build", "-t", image_name, "-f", dockerfile_path, base_dir], capture_output=True, text=True)
    return p.returncode == 0


def ensure_container(container_name: str, image_name: str, workspace_path: str) -> bool:
    """创建用于生成代码的容器，映射 project_files 目录到 /temp_output"""
    subprocess.run(["docker", "rm", "-f", container_name], capture_output=True, text=True)

    # 创建宿主机 project_files 目录
    project_files_dir = os.path.join(workspace_path, "project_files")
    os.makedirs(project_files_dir, exist_ok=True)
    try:
        os.chmod(project_files_dir, 0o777)
    except Exception:
        pass

    # 映射 project_files 目录到容器的 /temp_output，不映射 /workspace
    # Linux rootless Docker 下用 bench-net 自定义网络与 llm-proxy 容器通信
    # macOS 原生支持 host.docker.internal，无需特殊处理
    import platform
    if platform.system() == "Linux":
        extra_args = ["--network=bench-net"]
    else:
        extra_args = []
    cmd = [
        "docker", "run", "-d", "--name", container_name,
        "-v", f"{project_files_dir}:/temp_output",
        *extra_args,
        image_name, "bash", "-c", "sleep infinity"
    ]
    # 使用 DEVNULL 避免 pipe 继承给 detached 容器导致 communicate() 死锁
    try:
        p = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
        return p.returncode == 0
    except subprocess.TimeoutExpired:
        return False


def copy_claude_home_to_workspace(container_name: str) -> None:
    """从容器复制 ~/.claude/projects/ 到 /temp_output/.claude_generate/projects/"""
    subprocess.run([
        "docker", "exec", container_name, "/bin/sh", "-lc",
        "if [ -d ~/.claude/projects ]; then mkdir -p /temp_output/.claude_generate && cp -r ~/.claude/projects /temp_output/.claude_generate/ || true; fi"
    ], capture_output=True, text=True)


def remove_container(container_name: str) -> None:
    subprocess.run(["docker", "rm", "-f", container_name], capture_output=True, text=True)


def compress_workspace_in_container(container_name: str) -> bool:
    """在容器内压缩 /workspace 目录到 /temp_output/workspace.tar.gz

    Args:
        container_name: 容器名称

    Returns:
        压缩是否成功
    """
    # 在容器内执行压缩，只排除 node_modules/.cache
    compress_cmd = (
        "tar -czf /temp_output/workspace.tar.gz "
        "--exclude='node_modules/.cache' "
        "-C /workspace . 2>/dev/null || true"
    )

    result = subprocess.run(
        ["docker", "exec", container_name, "/bin/sh", "-c", compress_cmd],
        capture_output=True,
        text=True,
        timeout=600  # 10分钟超时
    )

    # 检查压缩是否成功（通过检查容器内文件）
    check_cmd = "test -f /temp_output/workspace.tar.gz && stat -c%s /temp_output/workspace.tar.gz"
    check_result = subprocess.run(
        ["docker", "exec", container_name, "/bin/sh", "-c", check_cmd],
        capture_output=True,
        text=True
    )

    if check_result.returncode == 0 and check_result.stdout.strip():
        size = int(check_result.stdout.strip())
        if size > 0:
            print(f"[INFO] Workspace compressed successfully: workspace.tar.gz ({size} bytes)")
            return True

    print(f"[ERROR] Failed to compress workspace in container {container_name}")
    print(f"[ERROR] stdout: {result.stdout}")
    print(f"[ERROR] stderr: {result.stderr}")
    return False


def iter_jsonl(path: str) -> Iterable[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        for idx, line in enumerate(f, start=1):
            line_stripped = line.strip()
            if not line_stripped:
                continue
            if line_stripped.startswith("#"):
                continue
            try:
                obj = json.loads(line_stripped)
                obj["_line_number"] = idx
                yield obj
            except json.JSONDecodeError as e:
                yield {
                    "_line_number": idx,
                    "_raw_line": line_stripped,
                    "_parse_error": f"Invalid JSON: {str(e)}",
                }


def derive_output_path(test_file: str, explicit_output: Optional[str]) -> str:
    if explicit_output:
        return explicit_output
    base_dir = os.path.dirname(test_file)
    base_name = os.path.basename(test_file)
    name, ext = os.path.splitext(base_name)
    out_name = f"{name}.results.jsonl"
    return os.path.join(base_dir, out_name)


def write_result_line(output_path: str, record: Dict[str, Any]) -> None:
    with open(output_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
