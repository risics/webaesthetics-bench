#!/usr/bin/env python3
"""
使用实际的 Claude CLI trace 数据测试流式转换
这是第一个 stream=true 的请求（haiku 模型）
"""

import json
import asyncio
import httpx
import sys
from pathlib import Path

async def test_real_claude_request():
    # 从命令行参数或默认文件读取
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = "test.jsonl"
    
    input_path = Path(input_file)
    
    # 如果是 .json 文件（来自 extract_failed_stream.py），直接读取
    if input_path.suffix == '.json':
        print(f"📄 从提取的失败请求文件读取: {input_file}")
        with open(input_path, 'r') as f:
            raw_request = json.load(f)
        headers = {
            "anthropic-version": "2023-06-01",
            "x-app": "cli",
            "user-agent": "claude-cli/2.0.31",
            "anthropic-beta": "claude-code-20250219,interleaved-thinking-2025-05-14,fine-grained-tool-streaming-2025-05-14"
        }
    # 如果是 .jsonl 文件（trace 日志），读取第一个 stream=true 的请求
    else:
        print(f"📄 从 trace 日志读取: {input_file}")
        with open(input_path, 'r') as f:
            for line in f:
                record = json.loads(line)
                if record.get('type') == 'agent_request' and record.get('raw_request', {}).get('stream'):
                    raw_request = record['raw_request']
                    headers = record.get('headers', {})
                    break
    
    print("=" * 80)
    print("使用真实 Claude CLI trace 数据测试")
    print("=" * 80)
    print(f"Model: {raw_request.get('model')}")
    print(f"Stream: {raw_request.get('stream')}")
    print(f"Messages: {len(raw_request.get('messages', []))}")
    print(f"Tools: {len(raw_request.get('tools', []))}")
    print(f"System: {len(raw_request.get('system', []))}")
    print(f"Max tokens: {raw_request.get('max_tokens')}")
    print("=" * 80)
    print()
    
    # 使用 Anthropic 端点（这是 Claude CLI 实际使用的）
    endpoint = "http://localhost:18000/v1/messages"
    
    # 构造headers（模拟 Claude CLI）
    request_headers = {
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
        "anthropic-version": headers.get("anthropic-version", "2023-06-01"),
        "x-app": headers.get("x-app", "cli"),
        "user-agent": headers.get("user-agent", "claude-cli/2.0.31"),
    }
    
    if "anthropic-beta" in headers:
        request_headers["anthropic-beta"] = headers["anthropic-beta"]
    
    print(f"发送到: {endpoint}")
    print(f"Headers: {json.dumps(request_headers, indent=2)}")
    print()
    
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            print("发送请求...")
            
            # 发送流式请求
            async with client.stream(
                "POST",
                endpoint,
                json=raw_request,
                headers=request_headers,
            ) as response:
                print(f"✓ 响应状态码: {response.status_code}")
                print(f"✓ Content-Type: {response.headers.get('content-type')}")
                print()
                
                if response.status_code != 200:
                    body = await response.aread()
                    print(f"错误响应: {body.decode('utf-8')}")
                    return
                
                print("-" * 80)
                print("SSE 事件流:")
                print("-" * 80)
                
                event_count = 0
                event_types = []
                buffer = b""
                
                async for chunk in response.aiter_bytes():
                    buffer += chunk
                    
                    # 按行分割
                    while b'\n' in buffer:
                        line, buffer = buffer.split(b'\n', 1)
                        
                        line_text = line.decode('utf-8', errors='ignore').strip()
                        if not line_text:
                            continue
                        
                        if line_text.startswith('event:'):
                            event_type = line_text.replace('event:', '').strip()
                            event_types.append(event_type)
                            event_count += 1
                        elif line_text.startswith('data:'):
                            data_text = line_text.replace('data:', '').strip()
                            try:
                                data = json.loads(data_text)
                                print(f"{json.dumps(data, ensure_ascii=False)}")
                            except:
                                print(f"{data_text}")
                
                from collections import Counter
                event_counts = Counter(event_types)
                
                print()
                print("-" * 80)
                print("✓ 流式响应成功完成！")
                print("-" * 80)
                print(f"总事件数: {event_count}")
                print(f"事件类型统计:")
                for evt, cnt in event_counts.items():
                    print(f"  {evt}: {cnt}")
                print()
                
                if event_count == 0:
                    print("⚠️  警告：没有接收到任何SSE事件！")
                
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_real_claude_request())

