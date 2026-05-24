from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import subprocess
import json
import shlex

import uvicorn

app = FastAPI()

def call_claude_code_on_host(anthropic_base_url: str, api_key: str, prompt: str, workspace_path: str, model_key: str, max_thinking_tokens: int = 0, http_proxy: str = "", no_proxy: str = "", timeout: int = 1800) -> Optional[str]:
    try:
        import shutil
        # 检测 CLI 是否存在
        if shutil.which("claude") is None:
            return {
                "is_error": True,
                "error": "claude CLI not found on PATH. Please install the claude CLI or add it to PATH."
            }

        # 组装命令：在工作空间内执行
        command = (
            f'cd {workspace_path} && '
            f'IS_SANDBOX=1 '
            f'{"MAX_THINKING_TOKENS=" + str(max_thinking_tokens) + " " if max_thinking_tokens > 0 else ""}'
            f'{("http_proxy=" + http_proxy + " https_proxy=" + http_proxy + " ") if http_proxy else ""}'
            f'{("no_proxy=" + no_proxy + " ") if no_proxy else ""}'
            f'ANTHROPIC_BASE_URL={anthropic_base_url} '
            f'ANTHROPIC_AUTH_TOKEN={api_key} '
            f'ANTHROPIC_MODEL={model_key} '
            f'ANTHROPIC_SMALL_FAST_MODEL={model_key} '
            f'ANTHROPIC_DEFAULT_OPUS_MODEL={model_key} '
            f'ANTHROPIC_DEFAULT_SONNET_MODEL={model_key} '
            f'ANTHROPIC_DEFAULT_HAIKU_MODEL={model_key} '
            f'CLAUDE_CODE_SUBAGENT_MODEL={model_key} '
            f'claude -p --dangerously-skip-permissions {shlex.quote(prompt)}'
        )
        print(command)
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=timeout)

        try:
            return {
                "is_error": False,
                "error": "",
                "stdout": result.stdout.strip(),
            }
        except json.JSONDecodeError as je:
            return {
                "is_error": True,
                "error": f"Invalid JSON output from claude CLI: {str(je)}",
                "stdout": result.stdout.strip()
            }
    except Exception as e:
        return {"is_error": True, "error": str(e)}

def call_claude_code_on_docker(anthropic_base_url: str, api_key: str, prompt: str, workspace_path: str, model_key: str, container_name: str, max_thinking_tokens: int = 0, http_proxy: str = "", no_proxy: str = "", timeout: int = 1800) -> Optional[str]:
    try:
        import shutil
        if shutil.which("docker") is None:
            return {
                "is_error": True,
                "error": "docker CLI not found on PATH. Please install Docker or add it to PATH."
            }
        inner_command = (
            f'cd {workspace_path} && '
            f'{"export http_proxy=" + http_proxy + " && export https_proxy=" + http_proxy + " && " if http_proxy else ""}'
            f'{"export no_proxy=" + no_proxy + " && " if no_proxy else ""}'
            f'{"MAX_THINKING_TOKENS=" + str(max_thinking_tokens) + " " if max_thinking_tokens > 0 else ""}'
            f'IS_SANDBOX=1 '
            f'ANTHROPIC_BASE_URL={anthropic_base_url} '
            f'ANTHROPIC_AUTH_TOKEN={api_key} '
            f'ANTHROPIC_API_KEY={api_key} '
            f'ANTHROPIC_MODEL={model_key} '
            f'ANTHROPIC_SMALL_FAST_MODEL={model_key} '
            f'ANTHROPIC_DEFAULT_OPUS_MODEL={model_key} '
            f'ANTHROPIC_DEFAULT_SONNET_MODEL={model_key} '
            f'ANTHROPIC_DEFAULT_HAIKU_MODEL={model_key} '
            f'CLAUDE_CODE_SUBAGENT_MODEL={model_key} '
            f'claude -p {shlex.quote(prompt)} --dangerously-skip-permissions --add-dir {workspace_path} --output-format stream-json --verbose'
        )
        command = ["docker", "exec", container_name, "/bin/sh", "-lc", inner_command]
        proc = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            stdout_bytes, stderr_bytes = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            # Kill the container first to close the pipe, then drain remaining buffer
            subprocess.run(["docker", "kill", container_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            proc.kill()
            remaining_stdout, remaining_stderr = proc.communicate()
            partial_stdout = remaining_stdout.decode("utf-8", errors="replace").strip()
            partial_stderr = remaining_stderr.decode("utf-8", errors="replace").strip()
            return {
                "is_error": True,
                "error": f"Timeout after {timeout}s",
                "stdout": partial_stdout,
                "stderr": partial_stderr,
            }
        stdout_text = stdout_bytes.decode("utf-8", errors="replace").strip()
        try:
            return {
                "is_error": False,
                "error": "",
                "stdout": stdout_text,
            }
        except json.JSONDecodeError as je:
            return {
                "is_error": True,
                "error": f"Invalid JSON output from claude CLI: {str(je)}",
                "stdout": stdout_text
            }
    except Exception as e:
        return {"is_error": True, "error": str(e)}

class ClaudeCodeRequest(BaseModel):
    anthropic_base_url: str
    api_key: str
    prompt: str
    workspace_path: str
    model_key: str

@app.post("/run")
def run_claude_code(req: ClaudeCodeRequest):
    result = call_claude_code_on_host(
        anthropic_base_url=req.anthropic_base_url,
        api_key=req.api_key,
        prompt=req.prompt,
        workspace_path=req.workspace_path,
        model_key=req.model_key,
    )

    # 如果是错误结构，抛出 HTTP 400
    if isinstance(result, dict) and result.get("is_error"):
        raise HTTPException(status_code=400, detail=result)

    # 直接返回函数结果
    return result

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    # 直接用 python 运行该文件时也可启动服务
    uvicorn.run(app, host="0.0.0.0", port=25113)
