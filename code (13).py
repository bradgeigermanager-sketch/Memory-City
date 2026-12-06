"""
stages/stage3_welding.py — S3 Stage 3: Welding — Synaptic Plasticity
Repo: MINERVA 2 (Trace creation) + CogMem (Synapse)
Bridge: Bridge 1 Encoding (part 3)
Adapter: firing-to-strength (To), strength-to-firing (From)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState
sys.path.append("src/chemical")
from synapse import Synapse, weld as synapse_weld

@dataclass
class Stage3Welding:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def weld_engram(self, engram: Engram, is_deep: bool, dopamine: float = None, attention: float = None) -> Engram:
        """
        Weld Engram: Glutamate -> AMPA -> NMDA -> Ca2+ -> CaMKII -> AMPA Insertion
        Deep encoding: Ca2+ 70, Difficulty 5.0, Stability 1.2
        Shallow encoding: Ca2+ 40, Difficulty 7.5, Stability 0.6
        """
        dopamine = dopamine if dopamine is not None else self.chemical.dopamine
        attention = attention if attention is not None else self.chemical.ap

        # LTP formula (Game FSRS-lite, consistent across all quests):
        # LTP = (Ca2+ / 100) * (Dopamine / 50) * (Attention / 15)
        if is_deep:
            ca2 = 70.0
            difficulty = 5.0
            base_stability = 1.2
            engram.confidence = 0.55
        else:
            ca2 = 40.0
            difficulty = 7.5
            base_stability = 0.6
            engram.confidence = 0.60  # Fluency illusion: shallow feels confident

        # Dopamine modulates difficulty: Difficulty = 10 - (Dopamine / 10)
        difficulty = max(1.0, min(10.0, 10 - (dopamine / 10)))

        # Synapse-level welding (from chemical/synapse.py)
        synapse = Synapse()
        synapse = synapse_weld(synapse, glutamate=ca2, depolarization=0.8, dopamine=dopamine)

        # Engram-level: Stability from synapse strength
        # Synapse strength = AMPA / 10. Deep: AMPA ~12 -> Stability 1.2, Shallow: AMPA ~10 -> Stability 0.6
        engram.ca2 = ca2
        engram.stability = base_stability
        engram.difficulty = difficulty
        engram.protein = self.chemical.protein
        engram.update_adapter_from_fsrs()
        return engram

    def elaborate(self, engram: Engram, connections: int) -> Engram:
        """
        Elaborative Encoding: More connections = More co-firing = More welding.
        Each connection adds 0.1 Stability.
        """
        engram.stability += connections * 0.1
        engram.difficulty = max(1.0, engram.difficulty - connections * 0.2)
        engram.update_adapter_from_fsrs()
        return engram

def weld_engram(engram: Engram, is_deep: bool, dopamine: float = 50.0) -> Engram:
    stage = Stage3Welding()
    return stage.weld_engram(engram, is_deep, dopamine)

# --- Test ---
if __name__ == "__main__":
    e_deep = Engram(fact="Hippocampus = Index")
    e_shallow = Engram(fact="Hippocampus = Index")
    stage = Stage3Welding()
    e_deep = stage.weld_engram(e_deep, is_deep=True, dopamine=60)
    e_shallow = stage.weld_engram(e_shallow, is_deep=False, dopamine=30)
    print(f"Deep: Ca2+={e_deep.ca2:.0f}, Stability={e_deep.stability:.1f}, Difficulty={e_deep.difficulty:.1f}, Confidence={e_deep.confidence:.2f}")
    print(f"Shallow: Ca2+={e_shallow.ca2:.0f}, Stability={e_shallow.stability:.1f}, Difficulty={e_shallow.difficulty:.1f}, Confidence={e_shallow.confidence:.2f}")
    print(f"→ Deep has higher Stability but LOWER Confidence than Shallow (Fluency Illusion)")
    # Elaborative Encoding
    e_elab = stage.elaborate(e_deep, connections=3)
    print(f"Elaborated (3 connections): Stability={e_elab.stability:.1f}, Difficulty={e_elab.difficulty:.1f}")