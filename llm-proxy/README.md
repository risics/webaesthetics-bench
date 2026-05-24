# LLM Proxy

> A unified LLM API proxy that converts between OpenAI and Anthropic formats and routes calls to the configured provider endpoint.

## Quick start

### 1. Install

```bash
pip install -e .
llm-proxy --help
```

### 2. Configure environment variables

Create a `.env` file (see `.env.example` for the full list):

```bash
ANTHROPIC_API_KEY=your-anthropic-api-key
OPENAI_API_KEY=your-openai-api-key
GEMINI_API_KEY=your-gemini-api-key
MOONSHOT_API_KEY=your-moonshot-api-key
DEEPSEEK_API_KEY=your-deepseek-api-key
MINIMAX_API_KEY=your-minimax-api-key
BIGMODEL_API_KEY=your-bigmodel-api-key

# Optional outbound proxy
# http_proxy=http://proxy.example.com:3128
# https_proxy=http://proxy.example.com:3128
```

### 3. Start a proxy instance

Each YAML under `config/` defines one provider/port. For example:

```bash
llm-proxy serve --config config/kimi_k2.5.yaml      # → http://0.0.0.0:18000
llm-proxy serve --config config/glm5_gateway.yaml   # → http://0.0.0.0:18001
llm-proxy serve --config config/deepseek_v3.yaml    # → http://0.0.0.0:18002
```

## Usage with Claude CLI

```bash
export ANTHROPIC_API_KEY="any-key"
export ANTHROPIC_BASE_URL="http://localhost:18000"

claude -p "hello"
```
