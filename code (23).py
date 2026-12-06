"""
loops/interactions.py — Loops Interacting
Why single-cause fails: Loops interact.
Stress ↑ -> PFC ↓ -> Source Fail ↑ -> False Memory ↑
Emotion Tag ↑ -> More Replay -> Stronger Trace
Dopamine (Social) -> False Weld Stronger
"""

import sys
sys.path.append("src/core")
from types import ChemicalState, Engram
from loop_dopamine import Loop1Dopamine
from loop_stress import Loop2Stress
from loop_emotion import Loop3Emotion
from loop_source import Loop4Source

def run_all_loops(engram: Engram, chemical: ChemicalState, threat: float = 0.0, emotion: float = 0.0, expected: float = 50.0, actual: float = 50.0, social: float = 0.0) -> dict:
    """Run all 4 loops in order: Dopamine -> Stress -> Emotion -> Source"""
    # Loop 1: Dopamine
    l1 = Loop1Dopamine(chemical=chemical)
    r1 = l1.step(expected, actual, engram)

    # Loop 2: Stress
    l2 = Loop2Stress(chemical=chemical)
    r2 = l2.step(threat, is_encoding=True)

    # Loop 3: Emotion
    l3 = Loop3Emotion(chemical=chemical)
    r3 = l3.step(engram.fact, emotion, engram)

    # Loop 4: Source (uses updated PFC from Loop 2)
    l4 = Loop4Source(chemical=chemical)
    r4 = l4.step(engram, social_approval=social)

    # Combined danger: Weak Trace + High Confidence
    is_danger = engram.accuracy < 0.6 and engram.confidence > 0.7

    return {
        "loop1_dopamine": r1,
        "loop2_stress": r2,
        "loop3_emotion": r3,
        "loop4_source": r4,
        "engram": {
            "stability": engram.stability,
            "confidence": engram.confidence,
            "accuracy": engram.accuracy,
            "alignment": engram.alignment,
            "is_false": engram.is_false,
        },
        "chemical": {
            "dopamine": chemical.dopamine,
            "cortisol": chemical.cortisol,
            "pfc_effective": chemical.pfc_effective(),
        },
        "is_danger_zone": is_danger,
        "danger_explanation": "Weak Trace + High Confidence = False Memory Risk" if is_danger else "Aligned",
    }

if __name__ == "__main__":
    from types import Engram, ChemicalState
    print("=== All Loops: Q1 Birthday (Suggestion + Social + Stress) ===")
    chem = ChemicalState(pfc=80, cortisol=20, dopamine=50)
    e = Engram(fact="I cried at birthday", stability=5.0, confidence=0.85, is_false=True)
    e.update_retention(0)
    result = run_all_loops(
        engram=e,
        chemical=chem,
        threat=20,  # Low stress
        emotion=60,  # Moderate emotion (birthday)
        expected=50, actual=80,  # Surprise: Sara says you cried -> DA Burst
        social=0.5,  # Social approval from Sara
    )
    print(f"  Loop 1 DA: {result['loop1_dopamine']['new_dopamine']:.1f}, Action: {result['loop1_dopamine']['action']}")
    print(f"  Loop 2 Cortisol: {result['loop2_stress']['cortisol']:.1f}, PFC Eff: {result['loop2_stress']['pfc_effective']:.1f}")
    print(f"  Loop 3 Emotion: Priority={result['loop3_emotion']['priority']:.2f}, Intrusion Risk={result['loop3_emotion']['intrusion_risk']:.2f}")
    print(f"  Loop 4 Source: Belief={result['loop4_source']['belief']:.2f}, Outcome={result['loop4_source']['outcome']}")
    print(f"  Danger Zone? {result['is_danger_zone']} — {result['danger_explanation']}")