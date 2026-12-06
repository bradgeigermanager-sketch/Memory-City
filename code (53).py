"""
integration/cogmem_to_beliefsim.py — S3 Stage 2 (CogMem) -> S2 Conceptual (BeliefSim)
Game Proxy: CogMemState is simplified snapshot of real CogMem architecture.
Real CogMem: Full architecture, not dataclass. See connectors.py for real API.
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState

@dataclass
class CogMemState:
    """Simplified CogMem output — Game Proxy for real CogMem architecture."""
    workbench_items: list[str]
    pfc_load: float  # 0-100
    pfc_capacity: float  # 0-100
    binding_errors: int
    attention_focus: str

@dataclass
class BeliefState:
    """BeliefSim input — Game Proxy for real BeliefSim prompt."""
    schema: str
    belief_strength: float  # 0-1
    susceptibility: float  # 0-1
    attention_bias: str

def cogmem_to_beliefsim(cogmem: CogMemState, current_schema: str = "Neutral") -> BeliefState:
    """
    CogMem Workbench -> BeliefSim Belief
    PFC Load -> Susceptibility: Overloaded PFC = More suggestible
    Binding Errors -> Belief drops IF PFC high enough to notice errors
    """
    susceptibility = max(0.1, min(0.95, cogmem.pfc_load / 100.0))
    if cogmem.pfc_capacity > 60:
        belief_strength = max(0.1, 0.7 - cogmem.binding_errors * 0.1)
    else:
        # Low PFC: Binding errors NOT noticed, Belief stays high (False Belief)
        belief_strength = 0.75
    return BeliefState(
        schema=current_schema,
        belief_strength=belief_strength,
        susceptibility=susceptibility,
        attention_bias=cogmem.attention_focus,
    )

def beliefsim_to_cogmem(belief: BeliefState) -> CogMemState:
    """
    Reverse: Belief -> CogMem Attention (S2 -> S3 Loop)
    Belief filters what you notice in Stage 1, which becomes Workbench in Stage 2.
    """
    pfc_load = max(10, 80 - belief.belief_strength * 50)
    workbench_items = [f"Schema-expected: {belief.schema}", f"Bias: {belief.attention_bias}"]
    return CogMemState(
        workbench_items=workbench_items,
        pfc_load=pfc_load,
        pfc_capacity=80,
        binding_errors=0,
        attention_focus=belief.attention_bias,
    )

if __name__ == "__main__":
    print("=== CogMem -> BeliefSim ===")
    cogmem = CogMemState(
        workbench_items=["bawled", "clown", "birthday"],
        pfc_load=60, pfc_capacity=80, binding_errors=0, attention_focus="crying",
    )
    belief = cogmem_to_beliefsim(cogmem, current_schema="I am sensitive")
    print(f"  Schema={belief.schema}, Belief={belief.belief_strength:.2f}, Susceptibility={belief.susceptibility:.2f}, Bias={belief.attention_bias}")
    print("\n=== Child (Low PFC) ===")
    child = CogMemState(
        workbench_items=["led by adult"], pfc_load=80, pfc_capacity=30, binding_errors=2, attention_focus="adult authority",
    )
    child_belief = cogmem_to_beliefsim(child, current_schema="Adult is right")
    print(f"  Belief={child_belief.belief_strength:.2f} (High despite errors, PFC low), Susceptibility={child_belief.susceptibility:.2f}")