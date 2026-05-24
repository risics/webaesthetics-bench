#!/usr/bin/env python3
"""
Bradley-Terry rating calculator for webpage aesthetics benchmark.

Bradley-Terry is an order-independent maximum-likelihood model:
  P(i beats j) = exp(β_i) / (exp(β_i) + exp(β_j))

Scores are normalized to the range [1000, 2000] via linear mapping.
"""
import json
import csv
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from collections import defaultdict
import logging

import numpy as np
from scipy.optimize import minimize

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

from config import RESULTS_DIR

BT_SCORE_MIN = 1000
BT_SCORE_MAX = 2000


class BTCalculator:
    """Bradley-Terry rating calculator (batch MLE)."""

    def __init__(self):
        self.matches: List[Tuple[str, str, str]] = []   # (model_a, model_b, "A"/"B"/"Tie")
        self.ratings: Dict[str, float] = {}             # populated after fit()
        self._fitted = False

    # ------------------------------------------------------------------
    # Data ingestion
    # ------------------------------------------------------------------

    def add_match(self, model_a: str, model_b: str, result: str):
        """
        Record a single match.

        Args:
            model_a: name of model A
            model_b: name of model B
            result: "A" (A wins), "B" (B wins), or "Tie" (split credit)
        """
        if result not in ("A", "B", "Tie"):
            return
        self.matches.append((model_a, model_b, result))
        self._fitted = False

    # ------------------------------------------------------------------
    # Fitting
    # ------------------------------------------------------------------

    def fit(self):
        """Compute BT scores via MLE and normalize to [1000, 2000]."""
        if not self.matches:
            return

        models = sorted({m for a, b, _ in self.matches for m in (a, b)})
        idx = {m: i for i, m in enumerate(models)}
        n = len(models)

        # Build win/tie counts
        # wins[i][j] = number of times i beat j (ties count as 0.5 each)
        wins = np.zeros((n, n))
        for a, b, result in self.matches:
            i, j = idx[a], idx[b]
            if result == "A":
                wins[i][j] += 1.0
            elif result == "B":
                wins[j][i] += 1.0
            else:  # Tie
                wins[i][j] += 0.5
                wins[j][i] += 0.5

        def neg_log_likelihood(beta):
            """Negative log-likelihood of Bradley-Terry model.

            log P(i beats j) = β_i - log(exp(β_i) + exp(β_j))
                              = -logaddexp(0, -(β_i - β_j))
            """
            total = 0.0
            for i in range(n):
                for j in range(i + 1, n):
                    n_ij = wins[i][j] + wins[j][i]
                    if n_ij == 0:
                        continue
                    diff = beta[i] - beta[j]
                    # -log P(i beats j) = logaddexp(0, -diff)
                    # -log P(j beats i) = logaddexp(0,  diff)
                    if wins[i][j] > 0:
                        total += wins[i][j] * np.logaddexp(0.0, -diff)
                    if wins[j][i] > 0:
                        total += wins[j][i] * np.logaddexp(0.0, diff)
            return total

        # Optimize with anchor: fix last model's beta = 0 to remove translational freedom
        def neg_ll_anchored(beta_free):
            beta = np.append(beta_free, 0.0)
            return neg_log_likelihood(beta)

        x0 = np.zeros(n - 1)
        result = minimize(neg_ll_anchored, x0, method='L-BFGS-B',
                          options={'maxiter': 10000, 'ftol': 1e-12, 'gtol': 1e-8})

        raw_scores = np.append(result.x, 0.0)  # shape: (n,)

        # Linear normalize to [BT_SCORE_MIN, BT_SCORE_MAX]
        lo, hi = raw_scores.min(), raw_scores.max()
        if hi > lo:
            normalized = BT_SCORE_MIN + (raw_scores - lo) / (hi - lo) * (BT_SCORE_MAX - BT_SCORE_MIN)
        else:
            normalized = np.full(n, (BT_SCORE_MIN + BT_SCORE_MAX) / 2.0)

        self.ratings = {models[i]: round(float(normalized[i]), 1) for i in range(n)}
        self._fitted = True
        logger.info(f"BT fit complete: {n} models, {len(self.matches)} matches")

    # ------------------------------------------------------------------
    # Results
    # ------------------------------------------------------------------

    def get_rankings(self) -> List[Tuple[str, float]]:
        """Return models sorted by BT score descending. Fits if needed."""
        if not self._fitted:
            self.fit()
        return sorted(self.ratings.items(), key=lambda x: x[1], reverse=True)

    def get_stats(self) -> Dict[str, dict]:
        """Return per-model win/loss/tie/win_rate stats."""
        stats = defaultdict(lambda: {"wins": 0, "losses": 0, "ties": 0,
                                     "total_matches": 0, "win_rate": 0.0})
        for a, b, result in self.matches:
            stats[a]["total_matches"] += 1
            stats[b]["total_matches"] += 1
            if result == "A":
                stats[a]["wins"] += 1
                stats[b]["losses"] += 1
            elif result == "B":
                stats[b]["wins"] += 1
                stats[a]["losses"] += 1
            else:
                stats[a]["ties"] += 1
                stats[b]["ties"] += 1

        for model, s in stats.items():
            contested = s["wins"] + s["losses"]
            s["win_rate"] = s["wins"] / contested if contested > 0 else 0.0

        return dict(stats)


# ------------------------------------------------------------------
# File I/O helpers
# ------------------------------------------------------------------

def load_comparison_results(results_file: Path) -> List[dict]:
    """Load comparison results from JSON file."""
    with open(results_file, "r", encoding="utf-8") as f:
        return json.load(f)


def calculate_bt_from_file(
    results_file: Path,
    use_both_directions: bool = True
) -> BTCalculator:
    """
    Build and fit a BTCalculator from a comparison results JSON file.

    Each record must have: model_a, model_b, choice ("A"/"B"/"Tie"), status, swapped.
    Both original and swapped records are used (choice is already normalised to the
    A/B positions in the record, so no extra swap logic is needed).
    """
    records = load_comparison_results(results_file)
    calc = BTCalculator()

    for r in records:
        if r.get("status") != "success":
            continue
        swapped = r.get("swapped", False)
        if not use_both_directions and swapped:
            continue

        model_a = r.get("model_a")
        model_b = r.get("model_b")
        choice = r.get("choice", "")
        if not model_a or not model_b or choice not in ("A", "B", "Tie"):
            continue

        calc.add_match(model_a, model_b, choice)

    logger.info(f"Loaded {len(calc.matches)} valid matches from {results_file.name}")
    calc.fit()
    return calc


# Backward-compatible alias (run_benchmark.py calls calculate_elo_from_file)
def calculate_elo_from_file(
    results_file: Path,
    use_both_directions: bool = True
) -> BTCalculator:
    return calculate_bt_from_file(results_file, use_both_directions)


def find_latest_results(results_dir: Path) -> Optional[Path]:
    """Find the most recently modified comparison_results_*.json file."""
    json_files = list(results_dir.glob("comparison_results_*.json"))
    if not json_files:
        return None
    return max(json_files, key=lambda f: f.stat().st_mtime)


# ------------------------------------------------------------------
# Display & persistence
# ------------------------------------------------------------------

def print_rankings(calculator: BTCalculator):
    """Print BT rankings table to stdout."""
    rankings = calculator.get_rankings()
    stats = calculator.get_stats()

    print("\n" + "=" * 80)
    print("Bradley-Terry Rankings")
    print("=" * 80)
    print(f"{'Rank':<6} {'Model':<30} {'BT Score':<12} {'W':<6} {'L':<6} {'T':<6} {'WR':<10}")
    print("-" * 80)

    for rank, (model, score) in enumerate(rankings, 1):
        s = stats.get(model, {})
        wins   = s.get("wins", 0)
        losses = s.get("losses", 0)
        ties   = s.get("ties", 0)
        wr     = s.get("win_rate", 0)
        print(f"{rank:<6} {model:<30} {score:<12.1f} {wins:<6} {losses:<6} {ties:<6} {wr:<10.1%}")

    print("=" * 80)


def save_rankings(calculator: BTCalculator, output_dir: Path = None):
    """Save BT rankings to timestamped JSON and latest CSV."""
    if output_dir is None:
        output_dir = RESULTS_DIR

    output_dir.mkdir(parents=True, exist_ok=True)

    rankings = calculator.get_rankings()
    stats    = calculator.get_stats()

    # JSON
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    json_file = output_dir / f"bt_rankings_{ts}.json"
    data = {
        "method": "bradley_terry",
        "score_range": [BT_SCORE_MIN, BT_SCORE_MAX],
        "total_matches": len(calculator.matches),
        "rankings": [
            {
                "rank":          rank,
                "model":         model,
                "bt_score":      score,
                "wins":          stats.get(model, {}).get("wins", 0),
                "losses":        stats.get(model, {}).get("losses", 0),
                "ties":          stats.get(model, {}).get("ties", 0),
                "win_rate":      round(stats.get(model, {}).get("win_rate", 0), 4),
                "total_matches": stats.get(model, {}).get("total_matches", 0),
            }
            for rank, (model, score) in enumerate(rankings, 1)
        ],
    }
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info(f"Rankings saved to: {json_file}")

    # CSV (always overwrite latest)
    csv_file = output_dir / "bt_rankings.csv"
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Rank", "Model", "BTScore", "Wins", "Losses", "Ties",
                         "WinRate", "TotalMatches"])
        for rank, (model, score) in enumerate(rankings, 1):
            s = stats.get(model, {})
            writer.writerow([
                rank, model, round(score, 1),
                s.get("wins", 0), s.get("losses", 0), s.get("ties", 0),
                round(s.get("win_rate", 0), 4),
                s.get("total_matches", 0),
            ])
    logger.info(f"Rankings CSV saved to: {csv_file}")

    return json_file


# ------------------------------------------------------------------
# CLI
# ------------------------------------------------------------------

def main():
    logger.info("=" * 60)
    logger.info("Bradley-Terry Rating Calculator")
    logger.info("=" * 60)

    results_file = find_latest_results(RESULTS_DIR)
    if not results_file:
        logger.error(f"No comparison results found in {RESULTS_DIR}")
        logger.info("Please run compare_aesthetics.py first")
        return

    logger.info(f"Using results file: {results_file}")

    calculator = calculate_bt_from_file(results_file)

    if not calculator.ratings:
        logger.error("No valid comparisons found")
        return

    print_rankings(calculator)
    save_rankings(calculator)

    logger.info("Bradley-Terry calculation complete!")


if __name__ == "__main__":
    main()
