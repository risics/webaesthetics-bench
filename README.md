# Webpage Aesthetics Benchmark

A benchmark framework for evaluating the visual aesthetic quality of LLM-generated webpages. Models are compared in a pairwise fashion and aggregated into a leaderboard.

## Evaluation Pipeline

```
Prompt → Model generates webpage code (Docker) → Local HTML screenshot → VLM pairwise comparison → Leaderboard
```

## Repository Structure

```
webaesthetics-bench/
├── config.py                 # Configuration (models, API, paths)
├── run_benchmark.py          # Main entry script
├── generate_webpages.py      # Webpage generation module (Docker-isolated)
├── screenshot_local.py       # Local HTML screenshot module
├── compare_aesthetics.py     # Pairwise aesthetic comparison module
├── bt_calculator.py          # Bradley-Terry ranking calculation
├── web-data-generation/      # Docker container running Claude Code
│   ├── Dockerfile
│   ├── claude_code_request.py
│   └── utils.py
├── llm-proxy/                # LLM proxy service
│   └── config/               # Per-model proxy configurations
├── data/
│   ├── prompts.json              # Full prompt set (136 tasks)
│   ├── prompts_60_english.json   # English translations of the 60 selected prompts
│   ├── selected_tasks_60.json    # 60-task subset used in the paper
│   └── task_categories_60.json   # Category labels for the 60 tasks
├── annotation_169pairs/      # 169 human-annotated pairs (Section 4.6)
└── output/
    ├── webpages/             # Generated webpage code (Chinese prompts)
    ├── webpages_english/     # Generated webpage code (English prompts)
    ├── screenshots/          # Webpage screenshots (Chinese)
    ├── screenshots_english/  # Webpage screenshots (English)
    └── results/              # Comparison results and rankings
```

## Quick Start

### 1. Install Dependencies

```bash
pip install playwright aiohttp pillow requests
python -m playwright install chromium
```

### 2. Ensure Docker Is Running

Webpage generation runs inside a Docker container so the host environment is not affected.

```bash
# Make sure Docker Desktop is running
docker info

# The first run will build the image automatically; or build it manually:
cd web-data-generation
docker build -t code-agent-default:v0.1 .
```

On a Linux server you also need to create the `bench-net` network (so the generation container can talk to the `llm-proxy` container):

```bash
docker network create bench-net
```

### 3. Prepare Prompt Data

The benchmark ships with the prompt data already populated:

- `data/prompts.json` — full pool (136 tasks)
- `data/selected_tasks_60.json` — the 60-task subset used in the paper
- `data/prompts_60_english.json` — English translations of the 60 selected prompts

If you want to use your own prompts, place the data into `data/prompts.json` in the following format:

```json
{
  "task_001": {
    "task_id": "task_001",
    "prompt": "Design and implement a ..."
  },
  "task_002": {
    "task_id": "task_002",
    "prompt": "Create a ..."
  }
}
```

### 4. Model Configuration

The project supports two types of models:

#### Anthropic-format models (direct provider endpoint, no proxy)

| Model | model_name | Notes |
|------|------------|------|
| claude-sonnet-4.6 | claude-sonnet-4-6 | Claude Sonnet 4.6 (calls https://api.anthropic.com) |
| claude-opus-4.6 | claude-opus-4-6 | Claude Opus 4.6 (calls https://api.anthropic.com) |

#### OpenAI-format models (require llm-proxy translation)

All OpenAI-format models need the corresponding `llm-proxy` Docker container running (see next section). Each proxy YAML in `llm-proxy/config/` points to the model's official provider endpoint.

| Model | model_name | Proxy port | Config file | Upstream endpoint |
|------|------------|----------|----------|----------|
| glm5 | glm-5 | 18001 | glm5_gateway.yaml | open.bigmodel.cn |
| glm-5-turbo | glm-5-turbo | 18008 | glm5_turbo.yaml | open.bigmodel.cn |
| kimi-k2.5 | kimi-k2.5 | 18000 | kimi_k2.5.yaml | api.moonshot.cn |
| deepseek-v3 | deepseek-v3-2-251201 | 18002 | deepseek_v3.yaml | api.deepseek.com |
| gemini-3.1-pro | gemini-3.1-pro-preview | 18003 | gemini_3_1_pro.yaml | generativelanguage.googleapis.com |
| gpt-5.2 | gpt-5.2-2025-12-11 | 18004 | gpt_5_2.yaml | api.openai.com |
| minimax-m2.7 | minimax-m2.7 | 18009 | minimax_m2.7_gateway.yaml | api.minimaxi.com |

Edit `config.py` to modify or add models.

### 5. Start the Proxy Service (OpenAI-format models)

**Linux server (recommended)**: launch the proxy as a Docker container so it automatically joins `bench-net`. Each proxy reads its API key from an environment variable defined in `llm-proxy/.env.example`. Example for the Kimi proxy:

```bash
export MOONSHOT_API_KEY=your-moonshot-api-key

docker run -d --name llm-proxy-kimi-k2-5 --network bench-net \
  -v /path/to/webaesthetics-bench:/app \
  -e MOONSHOT_API_KEY=$MOONSHOT_API_KEY \
  code-agent-default:v0.1 \
  bash -c 'pip install -q fastapi uvicorn pydantic-settings loguru pyyaml openai httpx typer rich psutil python-dotenv && cd /app/llm-proxy && python3 -m llm_proxy.cli serve --config config/kimi_k2.5.yaml'
```

For other models, swap the config file, the container name, and the corresponding `${PROVIDER}_API_KEY` environment variable (see the table above for which YAML uses which key). Container names must replace `.` with `-` to satisfy Claude Code's URL validation.

**Local development (macOS)**: launch as a plain Python process; the generation container reaches it via `host.docker.internal`:

```bash
cd llm-proxy
python -m llm_proxy.cli serve --config config/glm5_gateway.yaml
```

**Note**: Anthropic-format models (e.g. claude-sonnet-4.6, claude-opus-4.6) do not need a proxy and can be used directly.

### 6. Run the Benchmark

**Full pipeline:**

```bash
python run_benchmark.py all
```

**Step by step:**

```bash
# Step 1: Generate webpages (all models, all tasks)
python run_benchmark.py generate

# Step 2: Screenshot
python run_benchmark.py screenshot

# Step 3: Pairwise comparison
python run_benchmark.py compare

# Step 4: Compute the ranking (ELO or Bradley-Terry)
python run_benchmark.py elo
```

**Restrict to specific models and tasks:**

```bash
# Select models (comma-separated)
python run_benchmark.py generate --models claude-sonnet-4.6,glm5,gpt-5.2

# Use a task-list JSON file (array format)
python run_benchmark.py generate --tasks-file data/selected_tasks_60.json

# Select individual tasks (comma-separated)
python run_benchmark.py generate --tasks new_001,new_002,verified_43

# Higher concurrency (when the server has enough resources)
python run_benchmark.py generate --models glm5,gpt-5.2 --tasks-file data/selected_tasks_60.json --workers 12
```

**Resume from a specific step:**

```bash
# Skip generation and start from screenshot
python run_benchmark.py all --start-from screenshot
```

## Command-Line Reference

### generate

```bash
python run_benchmark.py generate [OPTIONS]

OPTIONS:
  --prompts PATH         Path to the prompt file
  --models LIST          Comma-separated list of models
  --tasks LIST           Comma-separated list of task IDs
  --tasks-file PATH      JSON file containing a task-ID array
  --workers N            Concurrency (one Docker container per worker)
```

### screenshot

```bash
python run_benchmark.py screenshot [OPTIONS]

OPTIONS:
  --webpages PATH      Webpage directory
  --screenshots PATH   Screenshot output directory
  --concurrent N       Concurrency (default 10)
```

### compare

```bash
python run_benchmark.py compare [OPTIONS]

OPTIONS:
  --screenshots PATH   Screenshot directory
  --results PATH       Result output directory
  --no-swap            Skip swapped-order comparison
```

### elo

```bash
python run_benchmark.py elo [OPTIONS]

OPTIONS:
  --results PATH           Results directory
  --comparison-file PATH   Specific comparison-result file
  --no-swap                Do not use swapped comparisons
```

## Output Format

### Comparison results (comparison_results_*.json)

```json
{
  "task_id": "verified_43",
  "model_a": "kimi-k2.5",
  "model_b": "glm5",
  "swapped": false,
  "status": "success",
  "choice": "A",
  "content": "[Verdict] A\n[Reason] ..."
}
```

- `choice`: A (model_a wins), B (model_b wins), Tie
- `swapped`: whether the image order was swapped (used to cancel position bias)

### ELO leaderboard (elo_rankings.csv)

```
Rank,Model,ELO,Wins,Losses,Ties,WinRate,TotalMatches
1,claude-sonnet-4.6,1560.2,32,12,2,0.717,46
2,glm5,1529.9,26,16,4,0.619,46
3,kimi-k2.5,1470.1,16,26,4,0.381,46
```

## Output Format Constraint

All models are required to produce a **single-file HTML** (`index.html`) with inline CSS and JavaScript, no npm or build tools, and external CDN links permitted. This constraint is enforced by the prepended prompt in `generate_webpages.py`, ensuring all models are compared under the same conditions.

## Adding a New Model

1. Add a model config file under `llm-proxy/config/` (OpenAI-format models)
2. Add the model to `MODELS` in `config.py`:

```python
# Anthropic format (direct)
"new-model": {
    "model_name": "new-model-name",
    "format": "anthropic",
    "base_url": "https://api.anthropic.com",
    "api_key": os.environ.get("ANTHROPIC_API_KEY", "YOUR_API_KEY_HERE"),
},

# OpenAI format (via llm-proxy)
"new-model": {
    "model_name": "new-model-name",
    "format": "openai",
    "base_url": "http://localhost:18006",  # llm-proxy port
},
```

3. Start the proxy service (OpenAI-format models)
4. Run the benchmark

## Notes

1. **Docker isolation**: webpage generation runs inside a container and does not affect the host's Claude Code configuration.
2. **Linux server**: `llm-proxy` must be launched as a Docker container joined to `bench-net`; `.` in container names must be replaced with `-` (Claude Code URL validation restriction).
3. **API key safety**: do not commit API keys to the repository.
4. **Resource usage**: the generation step consumes a large number of tokens — test with a small task subset first.
5. **Position bias**: by default we run both orderings of each comparison to cancel the judge's position bias.
6. **Screenshot quality**: rendering a local HTML may miss external resources (CDN-hosted fonts, etc.).
7. **glm5 streaming requirement**: the glm5 API requires streaming when `max_tokens > 16000`, which must go through `llm-proxy` rather than a direct connection.
8. **China network environment**: model-generated HTML pages reference JavaScript libraries (Chart.js, D3.js, etc.) hosted on `cdnjs.cloudflare.com` by default. From mainland China, this CDN may be unstable and cause charts to render incompletely. Before taking screenshots, you can batch-replace `cdnjs.cloudflare.com/ajax/libs/` with a domestic mirror (e.g. `cdn.bootcdn.net/ajax/libs/`) to guarantee full rendering.
9. **4 non-standard webpage paths**: in the Chinese `output/webpages/`, the `index.html` for the following 4 task/model combinations is not at the top level but inside a sub-directory. The original screenshots were generated from these sub-directory paths, so the evaluation results are unaffected; for re-rendering or follow-up analysis, please read the actual paths listed below:

    | Task / Model | Actual HTML path |
    |---|---|
    | `new_065/kimi-k2.5/` | `output/index.html` |
    | `verified_43/glm5/` | `project_files/index.html` |
    | `vibe_aura_7405/kimi-k2.5/` | `output/index.html` |
    | `vibe_aura_8954/kimi-k2.5/` | `output/index.html` |

## Sample Result

An example leaderboard over 60 tasks and multiple models:

```
================================================================================
ELO Rankings
================================================================================
Rank   Model                          ELO        W      L      T      WR
--------------------------------------------------------------------------------
1      claude-sonnet-4.6              1560.2     32     12     2      71.7%
2      claude-opus-4.6                1545.1     30     14     2      68.2%
3      glm5                           1529.9     26     16     4      61.9%
4      kimi-k2.5                      1470.1     16     26     4      38.1%
================================================================================
```
