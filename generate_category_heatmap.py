#!/usr/bin/env python3
"""
Per-category BT rank heatmap (Figure 2 for paper Section 4.2)
9 models x 6 categories, color = rank (1 = dark green / best, 9 = dark red / worst)
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load data
with open("output/results/per_category_and_swap_ablation_20260511.json") as f:
    data = json.load(f)

# Column order from paper Table 3 (must match paper Table 3)
CATEGORIES = ['Marketing & Branding', 'Data Visualization', 'Business Systems',
              'Developer Tools', 'Games & Interactive', 'Utilities & Productivity']
CAT_LABELS = ['Marketing', 'DataViz', 'Business', 'DevTools', 'Games', 'Utilities']

# Row order from paper Table 3 (by overall rank)
MODELS = [
    'claude-sonnet-4.6', 'claude-opus-4.6', 'glm-5-turbo', 'kimi-k2.5',
    'glm5', 'minimax-m2.7', 'gemini-3.1-pro', 'gpt-5.2', 'deepseek-v3'
]
MODEL_LABELS = [
    'Claude-sonnet-4.6 (#1)', 'Claude-opus-4.6 (#2)', 'GLM-5-Turbo (#3)', 'Kimi-K2.5 (#4)',
    'GLM-5 (#5)', 'MiniMax-M2.7 (#6)', 'Gemini-3.1-Pro (#7)', 'GPT-5.2 (#8)', 'DeepSeek-V3 (#9)'
]

# Build the 9x6 rank matrix
ranks = data['category_ranks']
M = np.zeros((len(MODELS), len(CATEGORIES)), dtype=int)
for i, m in enumerate(MODELS):
    for j, c in enumerate(CATEGORIES):
        M[i, j] = ranks[c][m]

# Draw heatmap
fig, ax = plt.subplots(figsize=(7.5, 5.5))
# Reverse RdYlGn: 1 (best) = green, 9 (worst) = red
cmap = plt.cm.RdYlGn_r
im = ax.imshow(M, cmap=cmap, vmin=1, vmax=9, aspect='auto')

# Annotate cells with rank values
for i in range(len(MODELS)):
    for j in range(len(CATEGORIES)):
        rank = M[i, j]
        # High-contrast text color
        text_color = 'white' if rank in (1, 9) else 'black'
        weight = 'bold' if rank == 1 else 'normal'
        ax.text(j, i, str(rank), ha='center', va='center',
                color=text_color, fontsize=11, fontweight=weight)

# Ticks / labels
ax.set_xticks(range(len(CATEGORIES)))
ax.set_xticklabels(CAT_LABELS, fontsize=10)
ax.set_yticks(range(len(MODELS)))
ax.set_yticklabels(MODEL_LABELS, fontsize=10)
ax.tick_params(axis='x', rotation=20)

# Colorbar
cbar = plt.colorbar(im, ax=ax, fraction=0.04, pad=0.03, ticks=[1, 3, 5, 7, 9])
cbar.set_label('Rank within category (1 = best)', fontsize=10)

ax.set_title('Per-Category BT Rankings (9 models × 6 categories)', fontsize=12, pad=10)
plt.tight_layout()

# Save
out_png = Path("output/results/figure2_per_category_heatmap.png")
out_pdf = Path("output/results/figure2_per_category_heatmap.pdf")
plt.savefig(out_png, dpi=200, bbox_inches='tight')
plt.savefig(out_pdf, bbox_inches='tight')
print(f"Saved: {out_png}")
print(f"Saved: {out_pdf}")
