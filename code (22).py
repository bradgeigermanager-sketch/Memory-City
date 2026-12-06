"""
loops/loop_source.py — S5 Loop 4: Source — Prefrontal Inspector
Repo: CogMem (PFC) + MINERVA 2 (Echo) + BeliefSim (Belief)
Bridge: Bridge 6 Source
Adapter: memory-to-source-tag (To), source-tag-to-belief (From)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState, Engram, SourceTag

@dataclass
class Loop4Source:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def step(self, engram: Engram, social_approval: float = 0.0) -> dict:
        """
        One loop step:
          Retrieved Memory -> Inspector Checks (Vividness, Detail, Coherence, Plausibility)
          -> Pass -> Correct Tag -> Belief Aligned
          -> Fail -> Rubber-Stamp -> Misattribution -> Confidence ↑ -> More Rehearsal -> Stronger False Trace -> Loop
        """
        # Inspector checks
        vividness = engram.vividness
        detail = 0.70  # Default, would come from Engram detail
        coherence = engram.coherence
        plausibility = 0.70
        score = (vividness + detail + coherence + plausibility) / 4.0
        eff_pfc = self.chemical.pfc_effective()
        threshold = 0.5 + (1 - eff_pfc / 100.0) * 0.3

        if score > threshold:
            # Pass: Inspector approves
            if engram.is_false:
                # False trace passed Inspector — this is the dangerous case
                # Inspector was fooled by vividness/coherence
                source_tag = SourceTag.PERCEIVED  # Misattribution
                belief = min(0.98, engram.vividness + social_approval * 0.2)
                outcome = "FAIL — Inspector fooled, False accepted as Perceived"
                # Loop: False belief -> More rehearsal -> Stronger false trace
                engram.stability *= 1.1
                engram.confidence = min(0.98, engram.confidence + 0.05)
            else:
                source_tag = SourceTag.PERCEIVED
                belief = engram.vividness
                outcome = "PASS — True trace correctly tagged as Perceived"
        else:
            # Fail: Inspector rejects or rubber-stamps?
            if eff_pfc < 50:
                # Rubber-stamp: Low PFC can't reject, accepts anyway
                source_tag = SourceTag.PERCEIVED  # Rubber-stamped
                belief = 0.95
                outcome = "RUBBER-STAMP — PFC <50, Inspector offline, accepts False"
                engram.stability *= 1.1
                engram.confidence = min(0.98, engram.confidence + 0.05)
            else:
                # High PFC rejects false
                source_tag = SourceTag.UNKNOWN
                belief = 0.20
                outcome = "REJECT — Inspector catches False, Nonbelieved"

        engram.source_tag = source_tag
        engram.belief = belief
        engram.update_adapter_from_fsrs()

        return {
            "score": score,
            "threshold": threshold,
            "effective_pfc": eff_pfc,
            "source_tag": source_tag.value,
            "belief": belief,
            "alignment": engram.alignment,
            "outcome": outcome,
            "loop": "Belief -> Rehearsal -> Stronger Trace -> More Vivid -> Higher Belief (Vicious Loop if False)",
        }

def source_loop(engram: Engram, chemical: ChemicalState = None, social_approval: float = 0.0) -> dict:
    loop = Loop4Source(chemical=chemical or ChemicalState())
    return loop.step(engram, social_approval)

# --- Test ---
if __name__ == "__main__":
    from types import Engram
    print("=== Loop 4: False Trace, PFC High (85) ===")
    chem_high = ChemicalState(pfc=85, cortisol=20)
    loop_high = Loop4Source(chemical=chem_high)
    e_false_high = Engram(fact="I cried", stability=5.0, vividness=0.85, confidence=0.85, is_false=True)
    r1 = loop_high.step(e_false_high, social_approval=0.5)
    print(f"  Score={r1['score']:.2f}, Threshold={r1['threshold']:.2f}, Belief={r1['belief']:.2f}, Outcome={r1['outcome']}")

    print("\n=== Loop 4: False Trace, PFC Low (40) ===")
    chem_low = ChemicalState(pfc=40, cortisol=85)
    loop_low = Loop4Source(chemical=chem_low)
    e_false_low = Engram(fact="I cried", stability=5.0, vividness=0.85, confidence=0.85, is_false=True)
    r2 = loop_low.step(e_false_low, social_approval=0.5)
    print(f"  Score={r2['score']:.2f}, Threshold={r2['threshold']:.2f}, Belief={r2['belief']:.2f}, Outcome={r2['outcome']}")

    print("\n=== Loop 4: True Trace, PFC High ===")
    e_true = Engram(fact="I smiled", stability=5.0, vividness=0.70, confidence=0.70, is_false=False)
    r3 = loop_high.step(e_true)
    print(f"  Belief={r3['belief']:.2f}, Outcome={r3['outcome']}")