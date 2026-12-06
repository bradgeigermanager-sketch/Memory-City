"""
glitches/collective.py — S6 Glitch 3: Collective, Flashbulb
Stage: S3 Stage 5 At Scale
Bridge: Bridge 6 Source (Collective)
Adapter: symbol-to-memory
Repo: Simulacra + OASIS + Misinformation Multi-Agent
Quest: Q5
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState

@dataclass
class Glitch3Collective:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def flashbulb(self, event: str, vividness: float, confidence: float, accuracy: float) -> dict:
        """
        Flashbulb Memory: Vivid, confident, declining accuracy.
        Confidence maintained by rehearsal, not accuracy.
        """
        # Rehearsal keeps confidence high even as accuracy decays
        # After 1 year: Accuracy drops 40%, Confidence drops 5%
        accuracy_after_1yr = accuracy * 0.60
        confidence_after_1yr = confidence * 0.95
        return {
            "event": event,
            "vividness": vividness,
            "confidence_before": confidence,
            "accuracy_before": accuracy,
            "confidence_after_1yr": confidence_after_1yr,
            "accuracy_after_1yr": accuracy_after_1yr,
            "alignment_before": 100 - abs(confidence * 100 - accuracy * 100),
            "alignment_after_1yr": 100 - abs(confidence_after_1yr * 100 - accuracy_after_1yr * 100),
            "mechanism": "Rehearsal maintains Confidence, but Accuracy decays. Confidence ≠ Accuracy.",
            "fix": "Corroboration: Check news reports, photos, not just 'I remember vividly'",
        }

    def collective_false(self, n_people: int, initial_belief: float, symbol: str) -> dict:
        """
        Collective False Memory: Symbol becomes cue, group reconsolidates around symbol.
        """
        # Symbol spreads: Each share increases collective belief by 0.05
        collective_belief = initial_belief
        for i in range(n_people):
            collective_belief = min(0.98, collective_belief + 0.05)
        return {
            "symbol": symbol,
            "n_people": n_people,
            "initial_belief": initial_belief,
            "collective_belief": collective_belief,
            "mechanism": "Symbol -> Cue -> Group Reconsolidation -> Collective Belief ↑",
            "fix": "Independent recall + Corroboration before group discussion",
        }

if __name__ == "__main__":
    g = Glitch3Collective()
    print("=== Glitch 3: Flashbulb (9/11, Challenger) ===")
    r1 = g.flashbulb("Where were you on 9/11?", vividness=0.95, confidence=0.95, accuracy=0.90)
    print(f"  Before: Conf={r1['confidence_before']:.2f}, Acc={r1['accuracy_before']:.2f}, Align={r1['alignment_before']:.1f}")
    print(f"  After 1yr: Conf={r1['confidence_after_1yr']:.2f}, Acc={r1['accuracy_after_1yr']:.2f}, Align={r1['alignment_after_1yr']:.1f}")
    print(f"  → Confidence stays high, Accuracy drops. Alignment drops.")
    print("\n=== Glitch 3: Collective False ===")
    r2 = g.collective_false(n_people=10, initial_belief=0.50, symbol="Clock at 10:25")
    print(f"  Symbol: {r2['symbol']}, Collective Belief: {r2['collective_belief']:.2f} (was {r2['initial_belief']:.2f})")