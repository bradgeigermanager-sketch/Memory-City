"""
stages/stage1_intake.py — S3 Stage 1: Intake — Thalamus Gate
Repo: CogMem (Attention Gate) + Feedback EVC (Visual Cortex)
Bridge: Bridge 1 Encoding (part 1)
Adapter: sensory-to-attention (To), attention-to-sensory (From)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState, Engram, MemoryType

@dataclass
class Stage1Intake:
    """
    Thalamus Gate: 11M bits in -> 50 bits attended -> Stage 2
    Gate controlled by: Attention (PFC) + Salience (ACh + NE) + Schema (Belief)
    """
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def gate(self, sensory_input: str, salience: float, attention: float, schema: str = "Neutral") -> dict:
        """
        Returns: {passed: bool, reason: str, engram_or_none}
        Salience: 0-100 — How attention-grabbing is input? (Novel, loud, emotional)
        Attention: 0-100 — How much PFC is available? (PFC after Cortisol tax)
        Schema: What belief filters intake? (S2B Schema -> Stage 1 Filter)
        """
        # Effective attention after Cortisol tax
        eff_attention = self.chemical.pfc_effective()
        # Gate threshold: If salience + attention > 100, passes. Else, discarded.
        # Schema bias: If input matches schema, gate lowers by 20 (schema facilitates)
        # If input contradicts schema, gate raises by 20 (schema blocks)
        schema_bonus = 0
        if schema.lower() in sensory_input.lower():
            schema_bonus = 20  # Schema-consistent -> Easier to notice
        elif schema != "Neutral" and schema != "":
            schema_bonus = -10  # Schema-inconsistent -> Harder to notice

        total = salience * 0.5 + eff_attention * 0.5 + schema_bonus

        if total < 50:
            return {
                "passed": False,
                "reason": "Inattentional Blindness — Truck never entered city",
                "total": total,
                "engram": None,
                "glitch": "Stage 1 Fail",
            }

        # Passed: Create Engram placeholder (not yet welded, Stage 3 does that)
        engram = Engram(
            fact=sensory_input,
            memory_type=MemoryType.EPISODIC,
            stability=0.0,  # Not yet welded
            retention=0.0,
            confidence=0.1,
            vividness=0.1,
        )
        return {
            "passed": True,
            "reason": "Passed Thalamus Gate",
            "total": total,
            "engram": engram,
            "glitch": None,
        }

    def attentional_blink(self, first_target: str, second_target: str, interval_ms: int) -> dict:
        """
        Attentional Blink: Second target missed if within ~500ms of first.
        """
        if interval_ms < 500:
            return {
                "first": first_target,
                "second": second_target,
                "second_seen": False,
                "reason": f"Attentional Blink — Second target {interval_ms}ms after first, missed",
            }
        else:
            return {
                "first": first_target,
                "second": second_target,
                "second_seen": True,
                "reason": "Interval >500ms, second target seen",
            }

def intake(sensory_input: str, salience: float, attention: float, chemical: ChemicalState = None, schema: str = "Neutral") -> dict:
    stage = Stage1Intake(chemical=chemical or ChemicalState())
    return stage.gate(sensory_input, salience, attention, schema)

# --- Test ---
if __name__ == "__main__":
    chem = ChemicalState(pfc=80, cortisol=20)  # Effective PFC = 80 * 0.84 = 67.2
    stage = Stage1Intake(chemical=chem)
    # High salience, high attention -> Pass
    r1 = stage.gate("Loud explosion", salience=90, attention=80)
    print(f"High salience: Passed={r1['passed']}, Total={r1['total']:.1f}")
    # Low salience, low attention -> Fail (Inattentional Blindness)
    r2 = stage.gate("Quiet conversation", salience=20, attention=30)
    print(f"Low salience: Passed={r2['passed']}, Reason={r2['reason']}")
    # Attentional Blink
    r3 = stage.attentional_blink("Target A", "Target B", interval_ms=300)
    print(f"Blink 300ms: Second seen={r3['second_seen']}")
    r4 = stage.attentional_blink("Target A", "Target B", interval_ms=600)
    print(f"Blink 600ms: Second seen={r4['second_seen']}")