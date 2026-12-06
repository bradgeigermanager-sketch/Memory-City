"""
glitches/aging.py — S6 Glitch 5: Aging, Court
Stage: Stage 2 + 4 + 5 | Bridge: Bridge 6 | Loop: Loop 4
Adapter: similar-to-distinct (To) — Pattern Separation
Repo: CogMem (Dentate Gyrus) + MINERVA 2
Quest: Q6
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState
import random

@dataclass
class Glitch5Aging:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def aging_parameters(self, age: int) -> dict:
        """Pattern Separation + PFC by age."""
        if age < 40:
            return {"separation": 0.90, "pfc": 85, "gist_bias": 0.20}
        elif age < 60:
            return {"separation": 0.70, "pfc": 70, "gist_bias": 0.40}
        else:
            return {"separation": 0.50, "pfc": 60, "gist_bias": 0.60}

    def pattern_separation_test(self, event_a: str, event_b: str, age: int) -> dict:
        """Two similar events: Are they kept distinct or merged?"""
        params = self.aging_parameters(age)
        separation = params["separation"]
        # If separation quality low, similar events merge
        merged = random.random() > separation
        if merged:
            result = "MERGED — Gist wins, Verbatim lost"
            false_alarm = True
            explanation = "Dentate Gyrus separation ↓, Gist ↑, Similar events merged into one gist."
        else:
            result = "DISTINCT — Verbatim preserved"
            false_alarm = False
            explanation = "Separation worked, A and B kept distinct."
        return {
            "age": age,
            "separation": separation,
            "event_a": event_a,
            "event_b": event_b,
            "merged": merged,
            "false_alarm": false_alarm,
            "result": result,
            "explanation": explanation,
            "fix": "Distinctive cues + Corroboration + Source Questions (T1+T2)",
        }

    def court_reliability(self, age: int, trace_strength: float) -> dict:
        """
        Court: Older eyewitness reliability.
        Strong traces stay strong, even in aging. Weak traces suffer.
        Older eyewitness is NOT unreliable overall — only for weak, similar, detail-heavy traces.
        """
        params = self.aging_parameters(age)
        # Strong trace: High Stability -> Still reliable
        # Weak trace: Low Stability -> Less reliable in aging
        if trace_strength > 10:
            reliability = 0.85  # Strong trace preserved
            verdict = "Reliable — Strong trace preserved, even at age 75"
        else:
            reliability = 0.50 + params["separation"] * 0.3
            verdict = "Less reliable — Weak trace + Low separation = Gist wins"
        return {
            "age": age,
            "trace_strength": trace_strength,
            "reliability": reliability,
            "verdict": verdict,
            "explanation": "Aging does NOT affect all memories equally. Strong + Emotional = Preserved.",
        }

if __name__ == "__main__":
    g = Glitch5Aging()
    r1 = g.pattern_separation_test("Man in blue, park, Tuesday", "Man in blue, park, Thursday", age=75)
    print(f"Age {r1['age']}: Separation={r1['separation']:.2f}, Merged={r1['merged']}, Result={r1['result']}")
    print(f"Fix: {r1['fix']}")
    r2 = g.court_reliability(age=75, trace_strength=20.0)
    print(f"\nCourt: Age 75, Strong Trace: Reliability={r2['reliability']:.2f}, Verdict={r2['verdict']}")
    r3 = g.court_reliability(age=75, trace_strength=1.0)
    print(f"Court: Age 75, Weak Trace: Reliability={r3['reliability']:.2f}, Verdict={r3['verdict']}")