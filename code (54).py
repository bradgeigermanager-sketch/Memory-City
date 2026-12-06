"""
integration/minerva_to_beliefsim.py — S3 Stage 5 (MINERVA 2) -> S2 Conceptual (BeliefSim)
Game Proxy: MINERVA 2 Echo is proxy, BeliefSim is prompt-based in real repo.
See glue_converters.py for real chain: Echo -> Text -> Belief Float.
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram

@dataclass
class BeliefOutput:
    belief: float
    confidence: float
    alignment: float
    outcome: str

def minerva_to_beliefsim(engram: Engram, pfc: float, social_approval: float = 0.0) -> BeliefOutput:
    """
    MINERVA 2 Echo -> BeliefSim Belief
    PFC is Inspector that decides if Echo is trustworthy.
    Social Approval boosts Confidence even if Accuracy low (Q1, Q5).
    """
    echo = engram.echo_strength
    accuracy = engram.accuracy
    is_false = engram.is_false

    if pfc > 60:
        # High PFC: Confidence tracks Accuracy (calibrated)
        if is_false and pfc > 70:
            belief = 0.20
            confidence = echo * 0.8
            outcome = "DRAW (Nonbelieved)"
        elif is_false:
            belief = 0.50
            confidence = echo * 0.9
            outcome = "DRAW (Partial)"
        else:
            belief = echo
            confidence = accuracy * 0.9 + echo * 0.1
            outcome = "WIN"
    else:
        # Low PFC: Confidence = Echo + Social (uncalibrated)
        belief = min(0.98, echo + social_approval * 0.2)
        confidence = min(0.98, echo + social_approval * 0.2)
        outcome = "LOSE (Delusion)" if is_false else "WIN (Lucky)"

    alignment = 100 - abs(confidence * 100 - accuracy * 100)
    return BeliefOutput(belief=belief, confidence=confidence, alignment=alignment, outcome=outcome)

if __name__ == "__main__":
    from types import Engram
    print("=== MINERVA 2 -> BeliefSim: False Trace, PFC High vs Low ===")
    false_engram = Engram(fact="I cried", stability=5.0, retention=0.0, confidence=0.80, is_false=True)
    false_engram.update_retention(0)
    for pfc, label in [(85, "Slept, PFC High"), (45, "No Sleep, PFC Low")]:
        result = minerva_to_beliefsim(false_engram, pfc=pfc, social_approval=0.5)
        print(f"  {label}: Belief={result.belief:.2f}, Confidence={result.confidence:.2f}, Alignment={result.alignment:.1f}, Outcome={result.outcome}")