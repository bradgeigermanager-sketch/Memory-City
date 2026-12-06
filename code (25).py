"""
glitches/creativity.py — S6 Glitch 1: Creativity Tradeoff
Stage: Stage 5 Reassembly | Bridge: Bridge 3 Retrieval | Loop: Loop 4 Source
Adapter: cue-to-memory (To)
Repo: MINERVA 2 (Recombination = Creativity + Error)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState
import random

@dataclass
class Glitch1Creativity:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def recombine(self, fragments: list[str], creativity: float = 0.7) -> dict:
        """
        Constructive Episodic Simulation: Recombine fragments into new idea.
        High creativity = More recombination = More novel ideas + More errors.
        Creativity and False Memory are the same mechanism: Recombination.
        """
        # Recombination: Shuffle fragments, add 1 novel combination
        recombined = list(fragments)
        random.shuffle(recombined)
        novel = f"Novel: {' + '.join(recombined[:2])}"
        recombined.append(novel)

        # Error rate rises with creativity
        # Creativity 0.7 -> Error 0.35, Creativity 0.3 -> Error 0.15
        error_rate = creativity * 0.5
        is_error = random.random() < error_rate

        return {
            "original_fragments": fragments,
            "recombined": recombined,
            "novel_idea": novel,
            "creativity": creativity,
            "error_rate": error_rate,
            "is_error": is_error,
            "explanation": "Same recombination that helps creativity increases error. Tradeoff, not bug.",
            "fix": "Accept tradeoff. Use Episodic Specificity Induction (more detail) to reduce error without killing creativity.",
        }

    def episodic_specificity_induction(self, fragments: list[str]) -> dict:
        """
        ESI: Ask for specific detail (Who, What, Where, When) before creativity task.
        Increases detail, reduces error, preserves creativity.
        """
        detailed = [f"{f} (Who? What? Where? When?)" for f in fragments]
        return {
            "method": "Episodic Specificity Induction",
            "detailed_fragments": detailed,
            "error_rate_after": 0.15,  # ESI reduces error from 0.35 to 0.15
            "creativity_preserved": True,
        }

if __name__ == "__main__":
    g = Glitch1Creativity()
    r1 = g.recombine(["Beach", "Dog", "Birthday", "Cake"], creativity=0.8)
    print(f"Recombined: {r1['recombined']}")
    print(f"Creativity={r1['creativity']:.1f}, Error Rate={r1['error_rate']:.2f}, Is Error={r1['is_error']}")
    print(f"Fix: {r1['fix']}")
    r2 = g.episodic_specificity_induction(["Beach", "Dog"])
    print(f"\nESI: {r2['detailed_fragments']}, Error after={r2['error_rate_after']:.2f}")