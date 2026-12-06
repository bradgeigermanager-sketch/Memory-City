"""
glitches/suggestibility.py — S6 Glitch 4: Suggestibility, Children
Stage: S3 Stage 3 Welding + S4 Bridge 6 Source
Bridge: Bridge 6 Source
Adapter: leading-to-imagination (From, Low Q, High S)
Repo: MINERVA 2 + BeliefSim
Quest: Q7
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState

@dataclass
class Glitch4Suggestibility:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def suggestibility_by_age(self, age: int) -> dict:
        """PFC matures with age. Younger = More suggestible."""
        if age < 7:
            pfc = 25
            susceptibility = 0.95
        elif age < 12:
            pfc = 40
            susceptibility = 0.85
        elif age < 18:
            pfc = 60
            susceptibility = 0.65
        else:
            pfc = 80
            susceptibility = 0.50
        return {
            "age": age,
            "pfc": pfc,
            "susceptibility": susceptibility,
            "mechanism": "Immature PFC (Inspector) + Authority = High suggestibility",
        }

    def imagination_inflation(self, imagined_times: int, pfc: float = 80.0) -> dict:
        """
        Imagination Inflation: Imagining an event increases belief it happened.
        Each imagination = Rehearsal = Stability ↑, Confidence ↑, even if false.
        """
        # Each imagination increases belief by 0.10, capped at 0.95
        belief = min(0.95, 0.30 + imagined_times * 0.10)
        # PFC moderates: High PFC reduces inflation
        if pfc > 70:
            belief = min(0.95, belief * 0.7)
        return {
            "imagined_times": imagined_times,
            "belief": belief,
            "pfc": pfc,
            "mechanism": "Imagining = Firing = Welding. Imagined trace feels like Perceived trace.",
            "fix": "Open questions only. No imagination exercises in interview.",
        }

    def leading_question(self, question: str, is_leading: bool, age: int) -> dict:
        """Leading question contains detail that becomes false memory."""
        age_info = self.suggestibility_by_age(age)
        if is_leading:
            # Leading question: "Did the man touch you with his red hat?"
            # Contains "red hat" — child imagines red hat -> False trace
            false_detail = "red hat" if "red hat" in question.lower() else "suggested detail"
            risk = age_info["susceptibility"] * 0.9
            return {
                "question": question,
                "is_leading": True,
                "false_detail": false_detail,
                "risk": risk,
                "outcome": f"Risk {risk:.2f} — Child may implant '{false_detail}' as memory",
                "fix": "Use open question: 'Tell me what happened.'",
            }
        else:
            return {
                "question": question,
                "is_leading": False,
                "risk": 0.10,
                "outcome": "Open question — Low risk, child retrieves own trace",
            }

if __name__ == "__main__":
    g = Glitch4Suggestibility()
    print("=== Glitch 4: Suggestibility by Age ===")
    for age in [5, 9, 15, 25]:
        r = g.suggestibility_by_age(age)
        print(f"  Age {age}: PFC={r['pfc']}, Susceptibility={r['susceptibility']:.2f}")
    print("\n=== Glitch 4: Imagination Inflation ===")
    for times in [0, 1, 3, 5]:
        r = g.imagination_inflation(imagined_times=times, pfc=30)  # Child PFC
        print(f"  Imagined {times}x, PFC 30: Belief={r['belief']:.2f}")
    print("\n=== Glitch 4: Leading vs Open ===")
    r1 = g.leading_question("Did the man touch you with his red hat?", is_leading=True, age=7)
    print(f"  Leading: Risk={r1['risk']:.2f}, Outcome={r1['outcome']}")
    r2 = g.leading_question("Tell me what happened.", is_leading=False, age=7)
    print(f"  Open: Risk={r2['risk']:.2f}, Outcome={r2['outcome']}")