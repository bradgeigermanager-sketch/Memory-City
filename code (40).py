"""
glitches/disorders.py — S6 Glitch 6: Disorders, Confabulation, Intrusion
Stage: S3 Stage 4 + 5
Bridge: Bridge 5 Cortisol + Bridge 6 Source
Adapter: trigger-to-fear (To, High Q 0.90, High S 0.95)
Repo: BeliefSim + CogMem
Quest: Q4
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, Adapter

@dataclass
class Glitch6Disorders:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def confabulation(self, warehouse_damage: float, pfc: float) -> dict:
        """
        Confabulation: Warehouse damaged + Inspector can't detect fill.
        Warehouse (Neocortex) has holes -> CA3 fills holes with gist -> Inspector (PFC) can't detect fill.
        This is NOT lying. Patient believes confabulation.
        """
        # Warehouse damage: 0-1, PFC: 0-100
        fill_probability = warehouse_damage * (1 - pfc / 100.0)
        return {
            "warehouse_damage": warehouse_damage,
            "pfc": pfc,
            "fill_probability": fill_probability,
            "mechanism": "Warehouse holes + Inspector offline = Fill with gist, believe it",
            "example": "Korsakoff: 'I went to work today' (actually in hospital 10 years)",
            "fix": "Corroboration, don't argue, check source (T2)",
        }

    def intrusion(self, trigger: str, fear_adapter: Adapter, safety_adapter: Adapter, cortisol: float, pfc: float) -> dict:
        """
        Intrusion: Trigger -> Fear Adapter wins -> Intrusion -> Cortisol ↑ -> PFC ↓ -> More Intrusion
        """
        fear_score = fear_adapter.quality * fear_adapter.strength * (1 + cortisol / 100.0)
        safety_score = safety_adapter.quality * safety_adapter.strength * (1 - cortisol / 200.0)
        if pfc < 50:
            fear_score *= 1.5  # Low PFC boosts fear
        if fear_score > safety_score:
            outcome = "INTRUSION — Fear adapter wins"
            new_cortisol = min(100, cortisol + 10)
            new_pfc = max(20, pfc - 5)
        else:
            outcome = "SAFE — Safety adapter wins"
            new_cortisol = max(20, cortisol - 15)
            new_pfc = min(90, pfc + 5)
        return {
            "trigger": trigger,
            "fear_score": fear_score,
            "safety_score": safety_score,
            "outcome": outcome,
            "new_cortisol": new_cortisol,
            "new_pfc": new_pfc,
            "mechanism": "Fear adapter (High Q, High S) dominates Safety (Low Q, Low S) until therapy retrains Safety",
            "fix": "EMDR / TF-CBT: Train Safety adapter to outcompete Fear (see Fixes)",
        }

    def korsakoff(self) -> dict:
        return {
            "disorder": "Korsakoff Syndrome",
            "cause": "Thiamine deficiency (alcohol) -> Mammillary bodies + Thalamus damage",
            "symptom": "Anterograde amnesia + Confabulation",
            "mechanism": "Cannot form new traces (Hippocampus/Thalamus) + Cannot detect fill (PFC) = Confabulation",
            "fix": "Thiamine, no alcohol, corroboration",
        }

    def alzheimers_false(self) -> dict:
        return {
            "disorder": "Alzheimer's",
            "mechanism": "Hippocampus + Neocortex damage -> Warehouse holes + Index broken -> Fill + False",
            "symptom": "False memories, confabulation, gist-based errors",
            "fix": "Corroboration, routine, distinctive cues",
        }

if __name__ == "__main__":
    g = Glitch6Disorders()
    print("=== Glitch 6: Confabulation ===")
    r1 = g.confabulation(warehouse_damage=0.80, pfc=30)
    print(f"  Warehouse Damage=0.80, PFC=30: Fill Prob={r1['fill_probability']:.2f}")
    print(f"  Example: {r1['example']}")
    print("\n=== Glitch 6: Intrusion (Q4) ===")
    fear = Adapter(name="trigger-to-fear", quality=0.90, strength=0.95)
    safety = Adapter(name="trigger-to-safety", quality=0.20, strength=0.30)
    r2 = g.intrusion(trigger="Loud noise", fear_adapter=fear, safety_adapter=safety, cortisol=90, pfc=40)
    print(f"  Fear={r2['fear_score']:.2f}, Safety={r2['safety_score']:.2f}, Outcome={r2['outcome']}")
    print(f"  New Cortisol={r2['new_cortisol']:.0f}, New PFC={r2['new_pfc']:.0f}")
    print("\n=== Glitch 6: Korsakoff ===")
    print(f"  {g.korsakoff()}")