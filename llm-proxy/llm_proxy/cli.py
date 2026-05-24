"""
LLM Proxy CLI

命令行接口，支持启动服务、测试、配置管理等功能
"""

import sys
import os
import signal
import socket
import psutil
from pathlib import Path
from typing import Optional, List, Tuple

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint
from rich.prompt import Confirm
from loguru import logger
from llm_proxy.logger_config import setup_logger

# 自动加载 .env 文件中的环境变量
from dotenv import load_dotenv
load_dotenv()

app = typer.Typer(
    name="llm-proxy",
    help="LLM Proxy Service - 统一的LLM API代理服务",
    add_completion=False,
)

console = Console()


def check_port_in_use(host: str, port: int) -> bool:
    """检查端口是否被占用"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    try:
        result = sock.connect_ex((host, port))
        return result == 0
    except Exception:
        return False
    finally:
        sock.close()


def find_process_on_port(port: int) -> List[Tuple[int, str]]:
    """查找占用指定端口的进程"""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            for conn in proc.connections(kind='inet'):
                if conn.laddr.port == port and conn.status == 'LISTEN':
                    cmdline = ' '.join(proc.info['cmdline'][:3]) if proc.info['cmdline'] else proc.info['name']
                    processes.append((proc.info['pid'], cmdline))
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return processes


def kill_process(pid: int) -> bool:
    """杀掉指定进程"""
    try:
        process = psutil.Process(pid)
        process.terminate()
        try:
            process.wait(timeout=5)
        except psutil.TimeoutExpired:
            process.kill()
            process.wait(timeout=3)
        return True
    except Exception as e:
        console.print(f"[yellow]警告: 无法杀掉进程 {pid}: {e}[/yellow]")
        return False


@app.command()
def serve(
    config: Optional[str] = typer.Option(
        None,
        "--config",
        "-c",
        help="配置文件路径",
    ),
    host: Optional[str] = typer.Option(
        None,
        "--host",
        "-h",
        help="服务监听地址",
    ),
    port: Optional[int] = typer.Option(
        None,
        "--port",
        "-p",
        help="服务监听端口",
    ),
    reload: bool = typer.Option(
        False,
        "--reload",
        help="启用自动重载（开发模式）",
    ),
    force: bool = typer.Option(
        False,
        "--force",
        "-f",
        help="强制启动，自动杀掉占用端口的进程",
    ),
    log_level: str = typer.Option(
        "INFO",
        "--log-level",
        "-l",
        help="日志级别 (DEBUG, INFO, WARNING, ERROR)",
    ),
):
    """启动LLM Proxy服务"""
    
    # 配置日志级别
    setup_logger(log_level)
    
    try:
        # 检查配置文件
        if not config:
            console.print("[bold red]错误:[/bold red] 必须指定配置文件")
            console.print("Usage: llm-proxy serve --config config/kimi_k2.5.yaml")
            console.print("\nAvailable config files: see config/*.yaml")
            raise typer.Exit(1)
        
        # 验证配置文件存在
        if not Path(config).exists():
            console.print(f"[bold red]错误:[/bold red] 配置文件不存在: {config}")
            raise typer.Exit(1)
        
        # 设置配置文件路径（供app.py使用）
        os.environ["LLM_PROXY_CONFIG"] = config
        
        # 加载配置
        from llm_proxy.config import get_config
        cfg = get_config(config)
        
        # 命令行参数覆盖配置文件
        if host:
            cfg.service.host = host
        if port:
            cfg.service.port = port
        
        # 检查端口是否被占用
        if check_port_in_use(cfg.service.host, cfg.service.port):
            console.print(f"[yellow]警告:[/yellow] 端口 {cfg.service.port} 已被占用")
            
            # 查找占用端口的进程
            processes = find_process_on_port(cfg.service.port)
            if processes:
                console.print("\n[cyan]占用端口的进程:[/cyan]")
                for pid, cmdline in processes:
                    console.print(f"  PID: [yellow]{pid}[/yellow]")
                    console.print(f"  命令: [dim]{cmdline}[/dim]")
                
                # 询问用户是否要杀掉进程
                if force:
                    should_kill = True
                else:
                    should_kill = Confirm.ask(
                        "\n是否要杀掉这些进程并继续启动服务?",
                        default=False
                    )
                
                if should_kill:
                    console.print("\n[cyan]正在停止旧进程...[/cyan]")
                    for pid, _ in processes:
                        if kill_process(pid):
                            console.print(f"[green]✓[/green] 已停止进程 {pid}")
                        else:
                            console.print(f"[red]✗[/red] 无法停止进程 {pid}")
                    
                    # 等待端口释放
                    import time
                    for i in range(10):
                        if not check_port_in_use(cfg.service.host, cfg.service.port):
                            break
                        time.sleep(0.5)
                    
                    if check_port_in_use(cfg.service.host, cfg.service.port):
                        console.print(f"[bold red]错误:[/bold red] 端口 {cfg.service.port} 仍被占用")
                        raise typer.Exit(1)
                else:
                    console.print("[yellow]已取消启动[/yellow]")
                    raise typer.Exit(0)
            else:
                console.print(f"[bold red]错误:[/bold red] 无法找到占用端口的进程")
                console.print("请手动检查并释放端口")
                raise typer.Exit(1)
        
        # 显示启动信息
        console.print()
        console.print(Panel.fit(
            f"[bold green]LLM Proxy Service[/bold green]\n\n"
            f"配置文件: [cyan]{config}[/cyan]\n"
            f"Provider: [cyan]{cfg.provider.type}[/cyan] ({cfg.provider.name})\n"
            f"监听地址: [yellow]http://{cfg.service.host}:{cfg.service.port}[/yellow]\n"
            f"轨迹日志: [magenta]{cfg.trace.directory}[/magenta]\n"
            f"默认模型: [blue]{cfg.default_big_model}[/blue] / [blue]{cfg.default_small_model}[/blue]",
            title="🚀 Starting Service",
            border_style="green",
        ))
        console.print()
        
        # 启动服务
        import uvicorn
        
        uvicorn.run(
            "llm_proxy.app:get_app",
            factory=True,
            host=cfg.service.host,
            port=cfg.service.port,
            reload=reload,
            log_level=cfg.service.log_level.lower(),
        )
    
    except typer.Exit:
        raise
    except KeyboardInterrupt:
        console.print("\n[yellow]服务已停止[/yellow]")
        raise typer.Exit(0)
    except Exception as e:
        console.print(f"\n[bold red]启动失败:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def test(
    url: str = typer.Option(
        "http://localhost:18000",
        "--url",
        "-u",
        help="LLM Proxy服务地址",
    ),
    model: str = typer.Option(
        "claude-3-5-sonnet-20241022",
        "--model",
        "-m",
        help="测试使用的模型",
    ),
    message: str = typer.Option(
        "Hello, how are you?",
        "--message",
        help="测试消息",
    ),
):
    """测试LLM Proxy服务"""
    
    import httpx
    import asyncio
    
    async def _test():
        console.print(f"[yellow]测试服务:[/yellow] {url}")
        console.print(f"[yellow]模型:[/yellow] {model}")
        console.print(f"[yellow]消息:[/yellow] {message}\n")
        
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                # 测试健康检查
                console.print("[cyan]1. 健康检查...[/cyan]")
                health_resp = await client.get(f"{url}/health")
                if health_resp.status_code == 200:
                    console.print("[green]✓ 健康检查通过[/green]")
                else:
                    console.print(f"[red]✗ 健康检查失败: {health_resp.status_code}[/red]")
                    return
                
                # 测试OpenAI接口
                console.print("\n[cyan]2. 测试OpenAI接口...[/cyan]")
                openai_resp = await client.post(
                    f"{url}/v1/chat/completions",
                    json={
                        "model": model,
                        "messages": [{"role": "user", "content": message}],
                        "max_tokens": 100,
                    }
                )
                
                if openai_resp.status_code == 200:
                    data = openai_resp.json()
                    content = data["choices"][0]["message"]["content"]
                    console.print("[green]✓ OpenAI接口测试通过[/green]")
                    console.print(f"[dim]响应: {content[:100]}...[/dim]")
                else:
                    console.print(f"[red]✗ OpenAI接口测试失败: {openai_resp.status_code}[/red]")
                    console.print(f"[dim]{openai_resp.text}[/dim]")
                
                console.print("\n[bold green]测试完成![/bold green]")
        
        except Exception as e:
            console.print(f"[bold red]测试失败:[/bold red] {e}")
            raise typer.Exit(1)
    
    asyncio.run(_test())


@app.command("config")
def config_cmd(
    action: str = typer.Argument(
        ...,
        help="操作: show (显示配置) | validate (验证配置)",
    ),
    config_file: Optional[str] = typer.Option(
        None,
        "--file",
        "-f",
        help="配置文件路径",
    ),
):
    """配置管理"""
    
    try:
        # 检查配置文件
        if not config_file:
            console.print("[bold red]错误:[/bold red] 必须指定配置文件")
            console.print("Usage: llm-proxy config show --file config/kimi_k2.5.yaml")
            raise typer.Exit(1)
        
        # 设置配置文件路径（供其他模块使用）
        os.environ["LLM_PROXY_CONFIG"] = config_file
        
        from llm_proxy.config import get_config
        cfg = get_config(config_file)
        
        if action == "show":
            # 显示配置
            table = Table(title="LLM Proxy Configuration", show_header=True)
            table.add_column("配置项", style="cyan")
            table.add_column("值", style="green")
            
            table.add_row("服务地址", f"{cfg.service.host}:{cfg.service.port}")
            table.add_row("日志级别", cfg.service.log_level)
            table.add_row("Provider类型", cfg.provider.type)
            table.add_row("Provider名称", cfg.provider.name)
            table.add_row("API地址", cfg.provider.base_url)
            table.add_row("默认大模型", cfg.default_big_model)
            table.add_row("默认小模型", cfg.default_small_model)
            table.add_row("轨迹目录", cfg.trace.directory)
            
            console.print(table)
            
            if cfg.model_mappings:
                console.print("\n[bold]模型映射:[/bold]")
                for src, dst in cfg.model_mappings.items():
                    console.print(f"  {src} -> {dst}")
        
        elif action == "validate":
            # 验证配置
            console.print("[cyan]验证配置...[/cyan]")
            
            errors = []
            
            # 基本验证
            if not cfg.provider.base_url:
                errors.append("Provider base_url未配置")
            
            if cfg.provider.type not in ["openai", "anthropic"]:
                errors.append(f"不支持的Provider类型: {cfg.provider.type}")
            
            if cfg.service.port < 1 or cfg.service.port > 65535:
                errors.append(f"无效的端口号: {cfg.service.port}")
            
            if errors:
                console.print("[bold red]配置验证失败:[/bold red]")
                for error in errors:
                    console.print(f"  [red]✗[/red] {error}")
                raise typer.Exit(1)
            else:
                console.print("[bold green]✓ 配置验证通过[/bold green]")
        
        else:
            console.print(f"[red]未知操作: {action}[/red]")
            console.print("支持的操作: show, validate")
            raise typer.Exit(1)
    
    except Exception as e:
        console.print(f"[bold red]配置错误:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def stop(
    port: int = typer.Option(
        18000,
        "--port",
        "-p",
        help="要停止的服务端口",
    ),
    force: bool = typer.Option(
        False,
        "--force",
        "-f",
        help="强制停止，不询问确认",
    ),
):
    """停止指定端口的LLM Proxy服务"""
    
    try:
        # 查找占用端口的进程
        processes = find_process_on_port(port)
        
        if not processes:
            console.print(f"[yellow]没有找到占用端口 {port} 的进程[/yellow]")
            raise typer.Exit(0)
        
        console.print(f"[cyan]找到以下进程占用端口 {port}:[/cyan]\n")
        for pid, cmdline in processes:
            console.print(f"  PID: [yellow]{pid}[/yellow]")
            console.print(f"  命令: [dim]{cmdline}[/dim]\n")
        
        # 询问用户确认
        if not force:
            should_stop = Confirm.ask("是否要停止这些进程?", default=False)
            if not should_stop:
                console.print("[yellow]已取消操作[/yellow]")
                raise typer.Exit(0)
        
        # 停止进程
        console.print("[cyan]正在停止进程...[/cyan]")
        success_count = 0
        for pid, _ in processes:
            if kill_process(pid):
                console.print(f"[green]✓[/green] 已停止进程 {pid}")
                success_count += 1
            else:
                console.print(f"[red]✗[/red] 无法停止进程 {pid}")
        
        if success_count > 0:
            console.print(f"\n[bold green]成功停止 {success_count} 个进程[/bold green]")
        else:
            console.print(f"\n[bold red]未能停止任何进程[/bold red]")
            raise typer.Exit(1)
    
    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[bold red]停止失败:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def health(
    url: str = typer.Option(
        "http://localhost:18000",
        "--url",
        "-u",
        help="LLM Proxy服务地址",
    ),
):
    """健康检查"""
    
    import httpx
    import asyncio
    
    async def _health():
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get(f"{url}/health")
                
                if resp.status_code == 200:
                    data = resp.json()
                    console.print("[bold green]✓ 服务健康[/bold green]")
                    console.print(f"状态: {data.get('status')}")
                    console.print(f"时间戳: {data.get('timestamp')}")
                    console.print(f"请求计数: {data.get('request_count', 0)}")
                else:
                    console.print(f"[bold red]✗ 服务异常 ({resp.status_code})[/bold red]")
                    raise typer.Exit(1)
        
        except Exception as e:
            console.print(f"[bold red]✗ 无法连接服务:[/bold red] {e}")
            raise typer.Exit(1)
    
    asyncio.run(_health())


@app.command()
def version():
    """显示版本信息"""
    from llm_proxy import __version__
    
    console.print(f"[bold]LLM Proxy[/bold] version [green]{__version__}[/green]")


def main():
    """CLI入口点"""
    app()


if __name__ == "__main__":
    main()

