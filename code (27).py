"""
glitches/collective.py — S6 Glitch 3: Collective, Flashbulb
Stage: Stage 5 At Scale | Bridge: Bridge 6 | Loop: Loop 4 At Scale
Adapter: symbol-to-memory (To)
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

    def flashbulb(self, event: str, emotional_intensity: float) -> dict:
        """
        Flashbulb Memory: Vivid, confident, declining accuracy.
        Confidence maintained by rehearsal, not accuracy.
        """
        vividness = min(0.98, emotional_intensity / 100.0 + 0.2)
        confidence = min(0.98, vividness + 0.1)  # Confidence high
        accuracy = max(0.1, 1.0 - (emotional_intensity / 100.0) * 0.3)  # Accuracy declines with time, but confidence doesn't
        # Simulate 1 year later: Accuracy drops to 0.60, Confidence stays 0.90
        accuracy_1yr = accuracy * 0.6
        confidence_1yr = confidence * 0.95  # Confidence barely drops
        return {
            "event": event,
            "vividness": vividness,
            "confidence_now": confidence,
            "accuracy_now": accuracy,
            "confidence_1yr": confidence_1yr,
            "accuracy_1yr": accuracy_1yr,
            "alignment_1yr": 100 - abs(confidence_1yr * 100 - accuracy_1yr * 100),
            "explanation": "Flashbulb: Confidence maintained by rehearsal, Accuracy declines. Confidence != Accuracy.",
            "fix": "Corroboration + Source Questions + Don't trust vividness alone",
        }

    def collective_false_memory(self, n_agents: int, true_fact: str, false_fact: str) -> dict:
        """Collective False Memory: Symbol becomes cue, group reconsolidates."""
        # Symbol: False fact is more vivid/shareable than true fact
        # Group converges to false fact because confident agents spread it
        collective_belief_false = 0.85  # Group believes false
        collective_belief_true = 0.15
        return {
            "true_fact": true_fact,
            "false_fact": false_fact,
            "collective_belief_false": collective_belief_false,
            "collective_belief_true": collective_belief_true,
            "explanation": "Symbol (clock, photo) becomes cue. Group reconsolidates around symbol. Collective can be confidently wrong.",
            "fix": "Corroboration + Source Questions + Independent records",
        }

    def collective_forgetting(self, fact: str) -> dict:
        """Collective Forgetting: Group stops rehearsing, memory fades for all."""
        return {
            "fact": fact,
            "effect": "Group stops rehearsing -> No reconsolidation -> Trace decays for all",
            "fix": "Rituals, memorials, records keep collective memory alive",
        }

if __name__ == "__main__":
    g = Glitch3Collective()
    r1 = g.flashbulb("Explosion at 10:30", emotional_intensity=90)
    print(f"Flashbulb: Vividness={r1['vividness']:.2f}, Confidence Now={r1['confidence_now']:.2f}, Accuracy Now={r1['accuracy_now']:.2f}")
    print(f"1 Year Later: Confidence={r1['confidence_1yr']:.2f}, Accuracy={r1['accuracy_1yr']:.2f}, Alignment={r1['alignment_1yr']:.1f}")
    print(f"Explanation: {r1['explanation']}")
    r2 = g.collective_false_memory(7, "Explosion at 10:30", "Explosion at 10:25 (clock symbol)")
    print(f"\nCollective: True Belief={r2['collective_belief_true']:.2f}, False Belief={r2['collective_belief_false']:.2f}")