"""
integration/fsrs_to_minerva.py — S3 Stage 4 (FSRS) -> Stage 5 (MINERVA 2)
Game Proxy: FSRS-to-MINERVA proxy, not real MINERVA 2.
Real MINERVA 2: Echo = sum(similarity^3 * trace) — See glue_converters.minerva_echo()

Logic:
  FSRS Stability -> MINERVA 2 Echo Strength (Vividness)
  FSRS Retention -> MINERVA 2 Trace Accuracy
  FSRS Difficulty -> MINERVA 2 Similarity Threshold (Pattern Separation)
"""

import sys
sys.path.append("src/core")
from types import Engram
import math

def fsrs_to_minerva(engram: Engram) -> dict:
    """
    Convert FSRS Engram -> MINERVA 2 Trace dict.
    Input: Engram (with stability, retention, difficulty)
    Output: {echo, familiarity, trace_accuracy, similarity_threshold, is_false}
    """
    # Stability -> Echo: Echo = 1 - exp(-Stability / 10)
    echo = 1 - math.exp(-max(0, engram.stability) / 10.0)
    echo = max(0.05, min(0.98, echo))

    # Retention -> Familiarity
    if engram.is_false:
        familiarity = echo  # False trace feels familiar because rehearsed
        trace_accuracy = 0.0
    else:
        familiarity = engram.retention * 0.9 + echo * 0.1
        trace_accuracy = engram.retention

    # Difficulty -> Similarity Threshold: High Difficulty = More Confusable
    # Difficulty 5.0 -> Threshold 0.70, Difficulty 7.5 -> Threshold 0.50
    similarity_threshold = max(0.30, 1.0 - (engram.difficulty / 10.0) * 0.6)

    return {
        "fact": engram.fact,
        "echo": echo,
        "familiarity": familiarity,
        "trace_accuracy": trace_accuracy,
        "similarity_threshold": similarity_threshold,
        "is_false": engram.is_false,
    }

def minerva_to_fsrs(minerva_trace: dict, success: bool, slept: bool, day: int = 0) -> Engram:
    """
    Reverse: MINERVA 2 Retrieval -> FSRS Update
    Retrieval success increases Stability (Testing Effect).
    Retrieval of false trace increases its Stability too (False Memory Strengthening).
    """
    echo = minerva_trace["echo"]
    # Echo -> Stability: Stability = -10 * ln(1 - Echo)
    old_stability = -10 * math.log(max(0.02, 1 - echo))
    if success:
        gain = 1.0 + echo * 1.5
        if slept:
            gain *= 1.5
        new_stability = old_stability * gain
    else:
        new_stability = old_stability * 0.5
    # Difficulty from Threshold
    new_difficulty = max(1.0, min(10.0, (1.0 - minerva_trace["similarity_threshold"]) * 10.0 + 2.0))
    engram = Engram(
        fact=minerva_trace["fact"],
        stability=new_stability,
        retention=minerva_trace["trace_accuracy"],
        difficulty=new_difficulty,
        reviews=1,
        is_false=minerva_trace["is_false"],
    )
    engram.update_retention(day)
    return engram

if __name__ == "__main__":
    from types import Engram
    print("=== FSRS -> MINERVA 2 ===")
    maya = Engram(fact="Hippocampus = Index", stability=32.0, retention=0.935, difficulty=5.0)
    leo = Engram(fact="Hippocampus = Index", stability=4.0, retention=0.554, difficulty=7.5)
    leo_false = Engram(fact="Hippocampus = Warehouse (FALSE)", stability=4.0, retention=0.0, difficulty=7.5, is_false=True)
    for e, name in [(maya, "Maya"), (leo, "Leo True"), (leo_false, "Leo False")]:
        trace = fsrs_to_minerva(e)
        print(f"  {name}: Stability={e.stability:.1f} -> Echo={trace['echo']:.2f}, Familiarity={trace['familiarity']:.2f}, Accuracy={trace['trace_accuracy']:.2f}, Threshold={trace['similarity_threshold']:.2f}")
    print("\n=== MINERVA 2 -> FSRS (Retrieval Success + Sleep) ===")
    trace = fsrs_to_minerva(maya)
    e2 = minerva_to_fsrs(trace, success=True, slept=True, day=10)
    print(f"  Maya: Stability 32.0 -> {e2.stability:.1f} (Testing Effect: Retrieval increases Stability)")