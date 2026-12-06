"""
glitches/disorders.py — S6 Glitch 6: Disorders, Confabulation, Intrusion
Stage: Stage 4 + 5 | Bridge: Bridge 5 + 6 | Loop: Loop 2 + 3
Adapter: trigger-to-fear (To) — High Quality (0.90), High Strength (0.95)
Repo: BeliefSim + CogMem
Quest: Q4
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, SourceTag

@dataclass
class Glitch6Disorders:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def confabulation(self, engram: Engram, warehouse_damage: float = 0.70) -> dict:
        """
        Confabulation: Warehouse damaged + Inspector can't detect fill.
        Brain fills gap with plausible detail, believes it.
        Not lying — brain genuinely believes filled detail.
        """
        # Warehouse damage: 0.70 = 70% of warehouse damaged
        # Inspector: PFC low, can't detect fill
        filled_detail = f"Filled detail (plausible, but invented): {engram.fact} + [invented detail]"
        engram.is_false = True
        engram.source_tag = SourceTag.UNKNOWN
        engram.confidence = 0.90  # High confidence, even though filled
        return {
            "warehouse_damage": warehouse_damage,
            "filled_detail": filled_detail,
            "is_false": True,
            "confidence": engram.confidence,
            "explanation": "Confabulation: Warehouse damaged, Inspector can't detect fill, Brain invents plausible detail and believes it. Not lying.",
            "fix": "Corroboration + Don't argue, redirect + External records",
        }

    def intrusion(self, trigger: str, fear_adapter_quality: float = 0.90, fear_strength: float = 0.95, safety_quality: float = 0.20) -> dict:
        """
        Intrusion: Trigger -> Fear Adapter wins over Safety Adapter.
        Fear: Q 0.90, S 0.95. Safety: Q 0.20, S 0.30.
        Fear wins because Quality + Strength both higher.
        """
        fear_score = fear_adapter_quality * fear_strength
        safety_score = safety_quality * 0.30  # Safety strength 0.30
        # Cortisol boosts Fear, suppresses Safety
        fear_score *= (1 + self.chemical.cortisol / 100.0)
        safety_score *= (1 - self.chemical.cortisol / 200.0)
        is_intrusion = fear_score > safety_score
        return {
            "trigger": trigger,
            "fear_score": fear_score,
            "safety_score": safety_score,
            "is_intrusion": is_intrusion,
            "explanation": "Intrusion: Fear adapter (High Q, High S) beats Safety adapter (Low Q, Low S).",
            "fix": "EMDR / TF-CBT: Train Safety adapter (Q 0.20 -> 0.85) until it outcompetes Fear.",
        }

    def korsakoff(self) -> dict:
        """Korsakoff Syndrome: Severe amnesia + Confabulation + No insight."""
        return {
            "condition": "Korsakoff Syndrome",
            "mechanism": "Thiamine deficiency -> Mammillary bodies + Thalamus damaged -> Anterograde Amnesia + Confabulation",
            "explanation": "Brain cannot form new memories, fills gaps with confabulation, believes them.",
        }

    def alzheimer_false_memory(self) -> dict:
        """False Memory in Alzheimer's: Gist preserved, Verbatim lost, Source lost."""
        return {
            "condition": "Alzheimer's",
            "mechanism": "Hippocampus + Neocortex damaged -> Gist preserved, Verbatim lost, Source lost",
            "explanation": "Patient remembers gist ('I went to store') but invents details ('I bought milk') and believes them.",
        }

if __name__ == "__main__":
    from types import Engram
    g = Glitch6Disorders()
    g.chemical.cortisol = 90
    e = Engram(fact="What happened yesterday?", confidence=0.50)
    r1 = g.confabulation(e, warehouse_damage=0.70)
    print(f"Confabulation: {r1['filled_detail']}")
    print(f"Is False={r1['is_false']}, Confidence={r1['confidence']:.2f}")
    print(f"Explanation: {r1['explanation']}")
    print("\n=== Intrusion ===")
    r2 = g.intrusion(trigger="Loud noise", fear_adapter_quality=0.90, safety_quality=0.20)
    print(f"Trigger={r2['trigger']}, Fear Score={r2['fear_score']:.2f}, Safety Score={r2['safety_score']:.2f}, Intrusion={r2['is_intrusion']}")
    print(f"Fix: {r2['fix']}")