"""
stages/stage5_reassembly.py — S3 Stage 5: Reassembly — Retrieval + Reconsolidation
Repo: MINERVA 2 (False-memory-simulations) + Misinformation Multi-Agent
Bridge: Bridge 3 Retrieval, Bridge 6 Source
Adapter: cue-to-memory (To), memory-to-cue (From)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, SourceTag
import random
import math

@dataclass
class Stage5Reassembly:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def retrieve(self, cue: str, engrams: list[Engram], pfc: float = None, social_approval: float = 0.0) -> dict:
        """
        MINERVA 2 Pattern Completion: Cue -> CA3 -> Echo -> Belief
        Returns: {engram, echo, familiarity, confidence, alignment, source_tag, is_false}
        """
        pfc = pfc if pfc is not None else self.chemical.pfc
        eff_pfc = self.chemical.pfc_effective() if pfc == self.chemical.pfc else pfc

        if not engrams:
            return {"engram": None, "echo": 0.0, "reason": "No traces to retrieve"}

        # Find best match: Cue substring in fact, or most similar (gist)
        best = None
        best_score = 0.0
        for e in engrams:
            # Similarity: Cue in fact? Fact in cue? Overlap?
            cue_lower = cue.lower()
            fact_lower = e.fact.lower()
            if cue_lower in fact_lower or fact_lower in cue_lower:
                score = 0.9
            else:
                # Gist similarity: Shared words
                cue_words = set(cue_lower.split())
                fact_words = set(fact_lower.split())
                overlap = len(cue_words & fact_words) / max(1, len(cue_words | fact_words))
                score = overlap
            # Weight by Stability (MINERVA 2: Strong traces have higher Echo)
            score *= (0.5 + e.echo_strength * 0.5)
            if score > best_score:
                best_score = score
                best = e

        if best is None:
            return {"engram": None, "echo": 0.0, "reason": "No match"}

        # Echo = MINERVA 2 Echo Strength = f(Stability) — already in Engram
        echo = best.echo_strength
        familiarity = best.familiarity

        # Confidence from Vividness + Social - PFC Correction (S2C)
        if eff_pfc > 60:
            confidence = echo * 0.7 + social_approval * 0.1 + (eff_pfc / 100) * 0.1
        else:
            confidence = echo * 0.8 + social_approval * 0.2
        confidence = max(0.05, min(0.98, confidence))

        # Source Check: PFC decides if Echo is from Perceived or Imagined
        # If trace is false and PFC high, Inspector catches it -> Nonbelieved
        # If trace is false and PFC low, Inspector rubber-stamps -> Delusion
        if best.is_false and eff_pfc > 70:
            source_tag = SourceTag.IMAGINED
            belief = 0.20  # Nonbelieved: Vivid but Not Believed
            outcome = "DRAW (Nonbelieved)"
        elif best.is_false and eff_pfc > 60:
            source_tag = SourceTag.UNKNOWN
            belief = 0.50
            outcome = "DRAW (Partial)"
        elif best.is_false:
            source_tag = SourceTag.PERCEIVED  # Misattribution: Imagined -> Perceived
            belief = min(0.98, echo + social_approval * 0.2)
            outcome = "LOSE (Delusion)"
        else:
            source_tag = best.source_tag
            belief = echo
            outcome = "WIN"

        # Reconsolidation: Trace becomes LABILE (2-6h) after retrieval
        # Anything co-active welds in — this is why retrieval is both learning and risk
        best.source_tag = source_tag
        best.belief = belief
        best.confidence = confidence

        return {
            "engram": best,
            "echo": echo,
            "familiarity": familiarity,
            "confidence": confidence,
            "belief": belief,
            "alignment": 100 - abs(confidence * 100 - best.accuracy * 100),
            "source_tag": source_tag,
            "is_false": best.is_false,
            "outcome": outcome,
            "reconsolidation_window": "OPEN (2-6h) — Trace labile, new info can weld in",
        }

    def reconsolidate(self, engram: Engram, new_info: str, is_true: bool) -> Engram:
        """
        Reconsolidation: After retrieval, trace is labile. New info welds in.
        If new_info is true, trace improves. If false, trace becomes false.
        This is Misinformation Effect: Suggestion during window welds false detail.
        """
        if is_true:
            engram.stability *= 1.1
            engram.confidence = min(0.95, engram.confidence + 0.05)
        else:
            # False info welds in — trace becomes false, but confidence rises
            engram.is_false = True
            engram.source_tag = SourceTag.UNKNOWN
            engram.confidence = min(0.98, engram.confidence + 0.10)
            # Stability stays — false trace feels as strong as true
        engram.update_retention(engram.last_review_day)
        engram.update_adapter_from_fsrs()
        return engram

def retrieve(cue: str, engrams: list[Engram], pfc: float = 80.0, social_approval: float = 0.0) -> dict:
    stage = Stage5Reassembly()
    return stage.retrieve(cue, engrams, pfc, social_approval)

# --- Test ---
if __name__ == "__main__":
    from types import Engram
    # True trace
    true_engram = Engram(fact="I was smiling at birthday", stability=5.0, retention=0.85, confidence=0.70)
    true_engram.update_retention(0)
    # False trace (from suggestion)
    false_engram = Engram(fact="I cried at birthday", stability=5.0, retention=0.0, confidence=0.80, is_false=True)
    false_engram.update_retention(0)

    stage = Stage5Reassembly()
    print("=== Retrieve True, PFC High (85) ===")
    r1 = stage.retrieve("birthday", [true_engram], pfc=85, social_approval=0.0)
    print(f"  Echo={r1['echo']:.2f}, Confidence={r1['confidence']:.2f}, Belief={r1['belief']:.2f}, Alignment={r1['alignment']:.1f}, Outcome={r1['outcome']}")

    print("\n=== Retrieve False, PFC High (85) — Should be Nonbelieved ===")
    r2 = stage.retrieve("birthday crying", [false_engram], pfc=85, social_approval=0.5)
    print(f"  Echo={r2['echo']:.2f}, Confidence={r2['confidence']:.2f}, Belief={r2['belief']:.2f}, Alignment={r2['alignment']:.1f}, Outcome={r2['outcome']}")

    print("\n=== Retrieve False, PFC Low (45) — Should be Delusion ===")
    r3 = stage.retrieve("birthday crying", [false_engram], pfc=45, social_approval=0.5)
    print(f"  Echo={r3['echo']:.2f}, Confidence={r3['confidence']:.2f}, Belief={r3['belief']:.2f}, Alignment={r3['alignment']:.1f}, Outcome={r3['outcome']}")

    print("\n=== Reconsolidation: False Info Welds In ===")
    e = Engram(fact="I was smiling", stability=5.0, retention=0.85)
    e = stage.reconsolidate(e, new_info="You bawled", is_true=False)
    print(f"  After false reconsolidation: Is False={e.is_false}, Confidence={e.confidence:.2f}")