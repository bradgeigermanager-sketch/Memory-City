"""
chemical/modulators.py — S1B Modulators
Repo: py-fsrs (Dopamine = Difficulty), BeliefSim (Cortisol -> Susceptibility)
Loop: Loop 1 Dopamine, Loop 2 Stress, Loop 3 Emotion
Bridge: Bridge 4 Dopamine, Bridge 5 Cortisol
"""

from dataclasses import dataclass

@dataclass
class Modulators:
    dopamine: float = 50.0
    cortisol: float = 20.0
    acetylcholine: float = 60.0
    norepinephrine: float = 50.0
    protein: float = 30.0
    bdnf: float = 50.0

def dopamine_from_error(expected: float, actual: float, current_dopamine: float = 50.0) -> tuple[float, float]:
    """
    Loop 1: Reward Prediction Error = Actual - Expected
    Returns (error, new_dopamine)
    """
    error = actual - expected
    if error > 0:
        new_da = min(100, current_dopamine + error * 0.5)  # Burst
    elif error < 0:
        new_da = max(0, current_dopamine + error * 0.5)  # Dip
    else:
        new_da = current_dopamine  # No change = No learning
    return error, new_da

def cortisol_tax(cortisol: float) -> float:
    """Loop 2: Cortisol tax on Hippocampus + PFC. 20->0.84, 90->0.28"""
    return max(0.1, 1.0 - (cortisol / 100.0) * 0.8)

def acetylcholine_mode(ach: float) -> str:
    """High ACh = Encode Mode, Low ACh = Replay Mode (Sleep)."""
    return "Encode" if ach > 50 else "Replay"

def protein_from_sleep(hours: float) -> float:
    """Sleep produces protein for Late LTP. 8h -> +30, 0h -> +0."""
    return min(60, hours * 3.75)