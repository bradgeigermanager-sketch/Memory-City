"""
loops/loop_stress.py — S5 Loop 2: Stress — Narrow The Lens
Repo: BeliefSim (Cortisol -> Susceptibility)
Bridge: Bridge 5 Cortisol
Adapter: threat-to-cortisol (From), cortisol-to-threat-meaning (To)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState

@dataclass
class Loop2Stress:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def step(self, threat_level: float, is_encoding: bool = True, is_retrieval: bool = False) -> dict:
        """
        One loop step:
          Threat -> HPA Axis -> Cortisol ↑ -> Hippocampus ↓ + PFC ↓ + Amygdala ↑ -> Narrowed Memory -> More Threat Sensitivity
        Timing matters:
          Stress at Encoding = Strong emotional memory, poor detail
          Stress at Retrieval = Impaired access + More false memory
        """
        # HPA Axis: Threat -> Cortisol
        cortisol_gain = threat_level * 0.5
        self.chemical.cortisol = min(100, self.chemical.cortisol + cortisol_gain)
        tax = self.chemical.cortisol_tax()
        pfc_eff = self.chemical.pfc_effective()
        hippocampus_eff = self.chemical.hippocampus * tax
        amygdala_boost = 1.0 + (self.chemical.cortisol / 100.0) * 0.5

        # Effect depends on timing
        if is_encoding:
            effect = "Stress at Encoding: Strong emotional memory, Vivid central threat, Absent detail (Weapon Focus)"
            detail_loss = threat_level * 0.3
        elif is_retrieval:
            effect = "Stress at Retrieval: Impaired access, More false memory, Gist wins"
            detail_loss = threat_level * 0.5
        else:
            effect = "Chronic Stress: Hippocampal shrinkage, Amygdala growth"
            detail_loss = threat_level * 0.2

        # Loop: Narrowed memory -> More threat sensitivity next time
        next_threat_sensitivity = min(100, threat_level + 5)

        return {
            "threat": threat_level,
            "cortisol": self.chemical.cortisol,
            "tax": tax,
            "pfc_effective": pfc_eff,
            "hippocampus_effective": hippocampus_eff,
            "amygdala_boost": amygdala_boost,
            "detail_loss": detail_loss,
            "effect": effect,
            "next_threat_sensitivity": next_threat_sensitivity,
        }

def stress_loop(threat_level: float, chemical: ChemicalState = None) -> dict:
    loop = Loop2Stress(chemical=chemical or ChemicalState())
    return loop.step(threat_level)

# --- Test ---
if __name__ == "__main__":
    loop = Loop2Stress()
    print("=== Loop 2: Threat 80 at Encoding ===")
    r1 = loop.step(threat_level=80, is_encoding=True)
    print(f"  Cortisol={r1['cortisol']:.1f}, PFC Eff={r1['pfc_effective']:.1f}, Hipp Eff={r1['hippocampus_effective']:.1f}")
    print(f"  Effect: {r1['effect']}")
    print("\n=== Loop 2: Threat 80 at Retrieval ===")
    loop2 = Loop2Stress()
    r2 = loop2.step(threat_level=80, is_encoding=False, is_retrieval=True)
    print(f"  Effect: {r2['effect']}")
    print(f"  Detail Loss: {r2['detail_loss']:.1f} (Higher at Retrieval)")