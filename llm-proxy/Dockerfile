# 多阶段构建Dockerfile

# 阶段1：构建阶段
FROM python:3.11-slim as builder

WORKDIR /build

# 安装构建依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir --user -r requirements.txt

# 阶段2：运行阶段
FROM python:3.11-slim

WORKDIR /app

# 从构建阶段复制已安装的包
COPY --from=builder /root/.local /root/.local

# 确保Python包在PATH中
ENV PATH=/root/.local/bin:$PATH

# 复制应用代码
COPY llm_proxy /app/llm_proxy
COPY config /app/config
COPY README.md /app/

# 创建日志目录
RUN mkdir -p /app/logs/traces

# 暴露端口
EXPOSE 18000

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import httpx; httpx.get('http://localhost:18000/health')" || exit 1

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV LLM_PROXY_HOST=0.0.0.0
ENV LLM_PROXY_PORT=18000

# 启动命令
CMD ["python", "-m", "llm_proxy.app"]






