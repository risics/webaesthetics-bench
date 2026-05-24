FROM --platform=linux/amd64 node:22-bookworm

# 更新包管理器并安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-venv \
    wget curl git xvfb \
    # 字体支持
    fonts-liberation \
    fonts-noto-color-emoji \
    # 国际化字体支持
    fonts-noto-cjk \
    fonts-noto-cjk-extra \
    fonts-wqy-zenhei \
    fonts-wqy-microhei \
    fonts-arphic-ukai \
    fonts-arphic-uming \
    # 其他语言字体
    fonts-dejavu-core \
    fonts-noto \
    # 清理缓存
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
RUN python3 -m venv /opt/venv
ENV VIRTUAL_ENV=/opt/venv
ENV PATH=/opt/venv/bin:$PATH
RUN pip install numpy pandas matplotlib

RUN npm config set registry https://registry.npmjs.org

# 安装 Claude CLI
RUN npm install -g @anthropic-ai/claude-code@2.0.14
ENV DISABLE_AUTOUPDATER=true
RUN echo 'export DISABLE_AUTOUPDATER=true' >> ~/.bashrc \
    && bash -lc 'source ~/.bashrc' \
    && echo 'export DISABLE_AUTOUPDATER=true' >> ~/.zshrc \
    && bash -lc 'source ~/.zshrc'
    
# Vue / React / TS 环境
RUN npm install -g \
    create-react-app \
    create-vue \
    vite \
    typescript \
    ts-node

RUN npm install -g pyodide

# 设置工作目录
WORKDIR /workspace

# 设置环境变量
ENV PYTHONPATH=/workspace
ENV NODE_PATH=/usr/local/lib/node_modules

# 默认命令
CMD ["bash"]

# 暴露常用端口
EXPOSE 3000 3001 3002 3003 8000 8080 5173 5000
