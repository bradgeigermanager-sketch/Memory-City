"""
glitches/aging.py — S6 Glitch 5: Aging, Court
Stage: S3 Stage 2 + 4 + 5
Bridge: Bridge 6 Source + Bridge 2 Consolidation
Adapter: similar-to-distinct (To) — Pattern Separation
Repo: CogMem + MINERVA 2
Quest: Q6
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState
import random

@dataclass
class Glitch5Aging:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def separation_by_age(self, age: int) -> dict:
        """Dentate Gyrus Pattern Separation declines with age."""
        if age < 40:
            separation = 0.90
            pfc = 85
        elif age < 60:
            separation = 0.70
            pfc = 70
        else:
            separation = 0.50
            pfc = 60
        return {
            "age": age,
            "separation": separation,
            "pfc": pfc,
            "mechanism": "Dentate Gyrus declines -> Similar events merge -> Gist wins, Verbatim lost",
        }

    def discriminate(self, age: int, event_a: str, event_b: str, seed: int = 42) -> dict:
        """Test: Can you distinguish A vs B?"""
        random.seed(seed)
        info = self.separation_by_age(age)
        # If separation low, merge
        merged = random.random() > info["separation"]
        if merged:
            return {
                "age": age,
                "event_a": event_a,
                "event_b": event_b,
                "merged": True,
                "outcome": "MERGED — Gist: 'Man in blue jacket, park, sometime' — False Alarm",
                "fix": "Distinctive cues + Corroboration + Source questions",
            }
        else:
            return {
                "age": age,
                "event_a": event_a,
                "event_b": event_b,
                "merged": False,
                "outcome": "DISTINCT — 'Tuesday: Yes, Thursday: No' — Correct",
            }

    def strong_trace_preserved(self, age: int, emotional_intensity: float) -> dict:
        """
        Aging does NOT affect all memories equally.
        Strong + Emotional = Preserved. Weak + Episodic detail = Lost.
        """
        # Strong trace: Stability high, even in aging
        stability = 20.0 * (emotional_intensity / 100.0) + 5.0
        return {
            "age": age,
            "emotional_intensity": emotional_intensity,
            "stability": stability,
            "preserved": stability > 10,
            "mechanism": "Strong traces stay strong. Aging affects detail, not gist or strong traces.",
            "court_note": "Older eyewitnesses are NOT unreliable overall. High-confidence older witnesses are as accurate as young.",
        }

if __name__ == "__main__":
    g = Glitch5Aging()
    print("=== Glitch 5: Separation by Age ===")
    for age in [25, 50, 75]:
        r = g.separation_by_age(age)
        print(f"  Age {age}: Separation={r['separation']:.2f}, PFC={r['pfc']}")
    print("\n=== Glitch 5: Discriminate Similar Events ===")
    r1 = g.discriminate(age=75, event_a="Man blue jacket Tuesday", event_b="Man blue jacket Thursday", seed=42)
    print(f"  Age 75: Merged={r1['merged']}, Outcome={r1['outcome']}")
    r2 = g.discriminate(age=25, event_a="Man blue jacket Tuesday", event_b="Man blue jacket Thursday", seed=42)
    print(f"  Age 25: Merged={r2['merged']}, Outcome={r2['outcome']}")
    print("\n=== Glitch 5: Strong Trace Preserved ===")
    r3 = g.strong_trace_preserved(age=75, emotional_intensity=90)
    print(f"  Age 75, Emotion 90: Stability={r3['stability']:.1f}, Preserved={r3['preserved']}")
    print(f"  Court: {r3['court_note']}")