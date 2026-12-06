"""
glitches/creativity.py — S6 Glitch 1: Creativity Tradeoff
Stage: S3 Stage 5 Reassembly
Bridge: Bridge 3 Retrieval
Adapter: cue-to-memory
Repo: MINERVA 2 (recombination)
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

    def recombine(self, fragments: list[str], creativity: float) -> dict:
        """
        Constructive Episodic Simulation: Recombine fragments into new idea.
        High creativity = More recombination = More novel ideas + More errors.
        Creativity and False Memory share the same mechanism: Recombination.
        """
        # Creativity 0-100: Higher = More combinations, more errors
        n_combinations = int(creativity / 20)  # 0-5 combinations
        novel_ideas = []
        errors = []
        for i in range(n_combinations):
            # Recombine 2 random fragments
            if len(fragments) >= 2:
                a, b = random.sample(fragments, 2)
                novel = f"{a} + {b} = Novel idea #{i+1}"
                novel_ideas.append(novel)
                # Error rate: Higher creativity = Higher error rate
                # Creativity 80 -> 40% error, Creativity 20 -> 10% error
                error_prob = creativity / 200.0
                if random.random() < error_prob:
                    errors.append(f"Error in '{novel}': Recombined fragments that never co-occurred")
        return {
            "novel_ideas": novel_ideas,
            "errors": errors,
            "creativity": creativity,
            "tradeoff": "Same recombination that helps creativity increases false memory. Accept tradeoff.",
            "fix": "Episodic Specificity Induction: Recall specific details before creative task -> Reduces error, keeps creativity",
        }

    def specificity_induction(self, fragments: list[str]) -> dict:
        """
        Fix: Episodic Specificity Induction — Recall specific details first.
        Reduces false memory, keeps creativity.
        """
        # Recall specific: Who, What, Where, When, Feeling for each fragment
        specific = []
        for frag in fragments:
            specific.append(f"Specific: {frag} — Who? What? Where? When? Feeling?")
        return {
            "specific_details": specific,
            "effect": "Specificity induction reduces recombination errors by 30%, keeps creativity",
            "adapter": "cue-to-memory (v2) — More specific cue = Less error",
        }

if __name__ == "__main__":
    g = Glitch1Creativity()
    print("=== Glitch 1: High Creativity (80) ===")
    r1 = g.recombine(["Clown", "Birthday", "Cake", "Balloon"], creativity=80)
    print(f"  Novel Ideas: {r1['novel_ideas']}")
    print(f"  Errors: {r1['errors']}")
    print(f"  Tradeoff: {r1['tradeoff']}")
    print("\n=== Fix: Specificity Induction ===")
    r2 = g.specificity_induction(["Clown", "Birthday"])
    print(f"  {r2['effect']}")