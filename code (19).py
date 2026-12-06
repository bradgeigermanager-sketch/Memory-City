"""
loops/loop_dopamine.py — S5 Loop 1: Dopamine — Learn Only From Surprise
Repo: py-fsrs (Difficulty = 10 - Dopamine/10)
Bridge: Bridge 4 Dopamine
Adapter: error-to-dopamine (To), dopamine-to-learning (From)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState, Engram

@dataclass
class Loop1Dopamine:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def step(self, expected: float, actual: float, engram: Engram = None) -> dict:
        """
        One loop step:
          Expectation -> Actual -> Prediction Error -> DA Burst/Dip -> Plasticity -> Updated Expectation
        """
        error = actual - expected
        if error > 0:
            # DA Burst: Strengthen
            self.chemical.dopamine = min(100, self.chemical.dopamine + error * 0.5)
            plasticity = self.chemical.dopamine / 50.0
            action = "DA Burst — Strengthen, Learn"
            if engram:
                engram.stability *= plasticity
                engram.difficulty = max(1.0, 10 - (self.chemical.dopamine / 10))
        elif error < 0:
            # DA Dip: Weaken
            self.chemical.dopamine = max(0, self.chemical.dopamine + error * 0.5)
            plasticity = max(0.2, self.chemical.dopamine / 50.0)
            action = "DA Dip — Weaken, Avoid"
            if engram:
                engram.stability *= 0.8
        else:
            # No error: No learning
            plasticity = 1.0
            action = "No Error — No Learning (Predictable = No Plasticity)"
        # Updated Expectation: Moves toward Actual
        new_expected = expected + error * 0.3
        return {
            "error": error,
            "new_dopamine": self.chemical.dopamine,
            "plasticity": plasticity,
            "action": action,
            "new_expected": new_expected,
        }

def dopamine_loop(expected: float, actual: float, chemical: ChemicalState = None) -> dict:
    loop = Loop1Dopamine(chemical=chemical or ChemicalState())
    return loop.step(expected, actual)

# --- Test ---
if __name__ == "__main__":
    loop = Loop1Dopamine()
    print("=== Loop 1: Surprise (Expected 50, Actual 80) ===")
    r1 = loop.step(expected=50, actual=80)
    print(f"  Error={r1['error']:.0f}, DA={r1['new_dopamine']:.1f}, Plasticity={r1['plasticity']:.2f}, Action={r1['action']}")
    print("\n=== Loop 1: Predictable (Expected 50, Actual 50) ===")
    r2 = loop.step(expected=50, actual=50)
    print(f"  Error={r2['error']:.0f}, DA={r2['new_dopamine']:.1f}, Action={r2['action']}")
    print("\n=== Loop 1: Worse than expected (Expected 80, Actual 50) ===")
    r3 = loop.step(expected=80, actual=50)
    print(f"  Error={r3['error']:.0f}, DA={r3['new_dopamine']:.1f}, Action={r3['action']}")