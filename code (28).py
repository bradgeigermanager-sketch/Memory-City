"""
glitches/suggestibility.py — S6 Glitch 4: Suggestibility, Children
Stage: Stage 3 + Bridge 6 | Loop: Loop 4 (Immature PFC)
Adapter: leading-to-imagination (From)
Repo: MINERVA 2 + BeliefSim
Quest: Q7
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, SourceTag

@dataclass
class Glitch4Suggestibility:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def child_parameters(self, age: int) -> dict:
        """Child PFC + Susceptibility by age."""
        if age < 7:
            return {"pfc": 25, "susceptibility": 0.95, "description": "Very high suggestibility, PFC immature"}
        elif age < 10:
            return {"pfc": 30, "susceptibility": 0.90, "description": "High suggestibility"}
        elif age < 14:
            return {"pfc": 50, "susceptibility": 0.70, "description": "Moderate suggestibility"}
        else:
            return {"pfc": 70, "susceptibility": 0.50, "description": "Adult-like"}

    def leading_question(self, engram: Engram, leading_detail: str, age: int, authority: float = 0.90) -> dict:
        """
        Leading Question: Adult words -> Child imagination -> Welding
        Authority = Dopamine: Adult = Trusted -> DA Burst -> Welding
        """
        params = self.child_parameters(age)
        pfc = params["pfc"]
        susceptibility = params["susceptibility"]

        # Suggestion accepted if Susceptibility * Authority > PFC threshold
        # Child PFC 30, Susceptibility 0.90, Authority 0.90 -> Suggestion accepted
        acceptance = susceptibility * authority
        pfc_threshold = pfc / 100.0
        accepted = acceptance > pfc_threshold

        if accepted:
            engram.is_false = True
            engram.source_tag = SourceTag.UNKNOWN
            engram.confidence = min(0.98, engram.confidence + 0.20)
            # Imagination Inflation: Imagining increases confidence even if false
            engram.vividness = min(0.98, engram.vividness + 0.20)

        return {
            "age": age,
            "pfc": pfc,
            "susceptibility": susceptibility,
            "authority": authority,
            "acceptance": acceptance,
            "accepted": accepted,
            "is_false": engram.is_false,
            "confidence": engram.confidence,
            "explanation": "Leading + Authority + Immature PFC = False memory implanted, not recovered.",
            "fix": "Open questions only. No leading, no repetition, no authority pressure.",
        }

    def imagination_inflation(self, engram: Engram, times_imagined: int) -> Engram:
        """Imagination Inflation: Imagining event increases belief it happened."""
        for _ in range(times_imagined):
            engram.confidence = min(0.98, engram.confidence + 0.10)
            engram.vividness = min(0.98, engram.vividness + 0.05)
        return engram

    def repeated_questioning(self, engram: Engram, times: int) -> Engram:
        """Repeated Questioning: Each repetition = Reconsolidation -> False strengthens."""
        for _ in range(times):
            engram.stability *= 1.1
            engram.confidence = min(0.98, engram.confidence + 0.05)
        return engram

if __name__ == "__main__":
    from types import Engram
    g = Glitch4Suggestibility()
    e = Engram(fact="What happened at school?", confidence=0.50, vividness=0.30)
    r1 = g.leading_question(e, leading_detail="Red hat", age=7, authority=0.90)
    print(f"Age {r1['age']}: PFC={r1['pfc']}, Susceptibility={r1['susceptibility']:.2f}, Accepted={r1['accepted']}")
    print(f"Is False={r1['is_false']}, Confidence={r1['confidence']:.2f}")
    print(f"Fix: {r1['fix']}")
    print("\n=== Imagination Inflation (3x) ===")
    e2 = Engram(fact="Event", confidence=0.40, vividness=0.30)
    e2 = g.imagination_inflation(e2, times_imagined=3)
    print(f"  Confidence after imagining 3x: {e2.confidence:.2f} (was 0.40, now higher, even though false)")