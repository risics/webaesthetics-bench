# Web Data Generation

A project for generating web evaluation data. Supports running Claude Code locally or in a Docker container and saving the output.

## Usage

### 1. Install dependencies
```bash
pip install fastapi uvicorn pydantic
```

Build the default image (first run only):
- Build locally: `docker build -f Dockerfile -t code-agent-default:v0.1 .`

### 2. Batch generation (see `run.sh` for a worked example)
```bash
export ANTHROPIC_API_KEY=your-anthropic-api-key
export ANTHROPIC_BASE_URL=https://api.anthropic.com
export WORKSPACE_PREFIX=${PWD}/workspace/claude-code  # absolute path where generated code is saved

# Test file
TEST_FILE=./html_svg_tasks_20_1208.jsonl

# Test model
MODEL_KEY=claude-sonnet-4-6

# Claude Code version baked into the default image
CC_VERSION=2.0.62

# Batch generation; supports local and container modes; per-task custom images supported,
# otherwise the default image is used (built on first use).

MAX_THINKING_TOKENS=32000
TIME_SUFFIX=$(date +%y_%m_%d_%H_%M)
if [ $MAX_THINKING_TOKENS -ne 0 ]; then
    MODEL_KEY_SUFFIXED="${MODEL_KEY}_thinking_${TIME_SUFFIX}"
else
    MODEL_KEY_SUFFIXED="${MODEL_KEY}_no_think_${TIME_SUFFIX}"
fi
mkdir -p $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED
chmod 777 $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED

# Run
python run_claude_code.py \
    --anthropic-base-url $ANTHROPIC_BASE_URL \
    --api-key $ANTHROPIC_API_KEY \
    --workspace-prefix $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED \
    --model-key $MODEL_KEY \
    --test-file $TEST_FILE \
    --output-file $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED/results.jsonl \
    --use-docker \
    --default-image code-agent-default:v0.1 \
    --concurrency 3 \
    --max-thinking-tokens $MAX_THINKING_TOKENS

    # Optional outbound HTTP proxy:
    # --http-proxy http://proxy.example.com:8888 \
    # --no-proxy 10.xxx.xxx.xxx

echo "===================================="
echo "Output file: $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED/results.jsonl"
echo "Done"
echo "===================================="

# Tool-call success rate (container mode only)
python calculate_scores.py $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED

echo "Output file: $WORKSPACE_PREFIX/v$CC_VERSION/$MODEL_KEY_SUFFIXED/scores.jsonl"
echo "Done"
```

## Alternative: serve as an HTTP service

1. Start the service
```bash
python claude_code_request.py
```

2. Send a request
```bash
curl -X POST "http://localhost:25113/run" -H "Content-Type: application/json" -d '{
    "anthropic_base_url": "https://api.anthropic.com",
    "api_key": "your-anthropic-api-key",
    "prompt": "Write a hello world program to hello.py",
    "workspace_path": "your-workspace",
    "model_key": "claude-sonnet-4-6"
}'
```
