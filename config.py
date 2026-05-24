#!/usr/bin/env python3
"""
Configuration for webpage aesthetics benchmark
"""
import os
from pathlib import Path

# ============== Paths ==============
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
WEBPAGES_DIR = OUTPUT_DIR / "webpages"      # Generated HTML files
SCREENSHOTS_DIR = OUTPUT_DIR / "screenshots" # Screenshot images
RESULTS_DIR = OUTPUT_DIR / "results"         # Comparison results

# ============== Model Generation Config ==============
# Each model points to the official provider endpoint. Set the corresponding
# API key via environment variable (e.g. export ANTHROPIC_API_KEY=sk-...).
# Models served via the local llm-proxy still point to localhost; the proxy
# config in llm-proxy/config/*.yaml has been updated to call official endpoints.

# Model configurations
# - format: "anthropic" = direct call in Anthropic format
# - format: "openai"    = call routed through llm-proxy for format conversion
MODELS = {
    # ===== Anthropic format models (direct connection) =====
    "claude-sonnet-4.6": {
        "model_name": "claude-sonnet-4-6",
        "format": "anthropic",
        "base_url": "https://api.anthropic.com",
        "api_key": os.environ.get("ANTHROPIC_API_KEY", "YOUR_API_KEY_HERE"),
    },
    "claude-opus-4.6": {
        "model_name": "claude-opus-4-6",
        "format": "anthropic",
        "base_url": "https://api.anthropic.com",
        "api_key": os.environ.get("ANTHROPIC_API_KEY", "YOUR_API_KEY_HERE"),
    },
    "glm5": {
        "model_name": "glm-5",
        "format": "openai",
        "base_url": "http://localhost:18001",  # llm-proxy (glm5_gateway.yaml)
    },
    # ===== OpenAI format models (via llm-proxy) =====
    "kimi-k2.5": {
        "model_name": "kimi-k2.5",
        "format": "openai",
        "base_url": "http://localhost:18000",  # llm-proxy
    },
    "deepseek-v3": {
        "model_name": "deepseek-v3-2-251201",
        "format": "openai",
        "base_url": "http://localhost:18002",  # llm-proxy
    },
    "gemini-3.1-pro": {
        "model_name": "gemini-3.1-pro-preview",
        "format": "openai",
        "base_url": "http://localhost:18003",  # llm-proxy
    },
    "gpt-5.2": {
        "model_name": "gpt-5.2-2025-12-11",
        "format": "openai",
        "base_url": "http://localhost:18004",  # llm-proxy
    },
    "glm-4.7": {
        "model_name": "glm-4.7",
        "format": "openai",
        "base_url": "http://localhost:18005",  # llm-proxy (glm_4.7_proxy.yaml)
    },
    "glm-5-turbo": {
        "model_name": "glm-5-turbo",
        "format": "openai",
        "base_url": "http://localhost:18008",  # llm-proxy (glm5_turbo.yaml)
    },
    "minimax-m2.7": {
        "model_name": "minimax-m2.7",
        "format": "openai",
        "base_url": "http://localhost:18009",  # llm-proxy (minimax_m2.7_gateway.yaml)
    },
}

# Generation timeout (seconds)
GENERATION_TIMEOUT = 5400

# ============== Screenshot Config ==============
VIEWPORT_WIDTH = 1920
VIEWPORT_HEIGHT = 1080
SCREENSHOT_TIMEOUT = 30000  # ms
MAX_SCREENSHOT_CONCURRENT = 10

# ============== Comparison Config ==============
# Judge model for aesthetic comparison (Gemini, OpenAI-compatible endpoint).
JUDGE_API_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
JUDGE_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
JUDGE_MODEL = "gemini-3.1-pro-preview"

# Comparison settings
MAX_COMPARE_CONCURRENT = 10
COMPARE_TIMEOUT = 180  # seconds
MAX_RETRIES = 2

# ============== ELO Config ==============
ELO_INITIAL = 1500
ELO_K_FACTOR = 32

# ============== Prompt Data ==============
# Path to prompt data file (JSONL or JSON format)
# Put your prompt data in the data/ directory
DATA_DIR = BASE_DIR / "data"
PROMPT_DATA_FILE = DATA_DIR / "prompts.json"  # 136 tasks (the original 36 + 100 from verified_synthetic_data_new)
