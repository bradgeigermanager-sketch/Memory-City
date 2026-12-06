"""
engine/simulator.py — Simulator: 1000 Sims for Q3 (FSRS)
Maps to: S3 Stage 4, Repo fsrs-rs (for 1M, use Rust, not Python loop)
For 1000 Sims, Python loop is fine. For 1M (OASIS scale), use fsrs-rs (Rust).
"""

import sys
sys.path.append("src/integration")
from unified_engine import UnifiedMemoryEngine
import random

def simulate_q3(n_sims: int = 1000, seed: int = 42) -> dict:
    """
    Simulate Q3 Exam 1000 times: Maya vs Leo.
    Maya: Deep + Spacing + Testing + Sleep. Leo: Cram + No Sleep.
    Returns: {maya_win_rate, leo_win_rate, maya_avg_retention, leo_avg_retention}
    """
    random.seed(seed)
    maya_wins = 0
    leo_wins = 0
    maya_retentions = []
    leo_retentions = []
    for i in range(n_sims):
        # Maya
        maya = UnifiedMemoryEngine(fact="Hippocampus = Index", pfc=85)
        maya.encode(is_deep=True, dopamine=60, day=0)
        for day in [1, 3, 7, 10]:
            maya.review(success=True, slept=True, day=day)
        maya.engram.update_retention(30)
        maya_retentions.append(maya.engram.retention)
        if maya.engram.retention > 0.80:
            maya_wins += 1
        # Leo
        leo = UnifiedMemoryEngine(fact="Hippocampus = Index", pfc=40, cortisol=85)
        leo.encode(is_deep=False, dopamine=30, day=10)
        leo.engram.stability = 4.0
        leo.engram.update_retention(30)
        leo_retentions.append(leo.engram.retention)
        if leo.engram.retention > 0.80:
            leo_wins += 1
    return {
        "n_sims": n_sims,
        "maya_win_rate": maya_wins / n_sims,
        "leo_win_rate": leo_wins / n_sims,
        "maya_avg_retention": sum(maya_retentions) / len(maya_retentions),
        "leo_avg_retention": sum(leo_retentions) / len(leo_retentions),
        "interpretation": "Maya should win ~90%, Leo ~10%. If not, FSRS multipliers are wrong.",
    }

if __name__ == "__main__":
    result = simulate_q3(n_sims=1000, seed=42)
    print("=== Q3 Simulator: 1000 Sims ===")
    print(f"  Maya Win Rate: {result['maya_win_rate']:.2%} (Target ~90%)")
    print(f"  Leo Win Rate: {result['leo_win_rate']:.2%} (Target ~10%)")
    print(f"  Maya Avg Retention: {result['maya_avg_retention']:.2%} (Target ~93%)")
    print(f"  Leo Avg Retention: {result['leo_avg_retention']:.2%} (Target ~55%)")
    print(f"  {result['interpretation']}")