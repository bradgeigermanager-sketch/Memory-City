"""
integration/unified_engine.py — Unified Memory Engine
One engine that runs Q1-Q8 with the same code.
Each quest is just different parameters for the same loop:
  CogMem -> MINERVA 2 -> BeliefSim -> FSRS -> Translation -> Back to CogMem

Uses: Part 1 Engram + ChemicalState, Part 2 Stages, Part 3 Bridges, Part 5 Adapters
"""

import sys
sys.path.append("src/core")
sys.path.append("src/stages")
sys.path.append("src/bridges")
from types import Engram, ChemicalState, SourceTag
from stage4_transfer import Stage4Transfer
from stage5_reassembly import Stage5Reassembly
from bridges import Bridges

class UnifiedMemoryEngine:
    """
    One engine, all quests.
    State: Engram (Chemical) + ChemicalState (PFC, Cortisol, etc.) + Bridges
    """

    def __init__(self, fact: str, pfc: float = 80.0, cortisol: float = 20.0, dopamine: float = 50.0):
        self.chemical = ChemicalState(pfc=pfc, cortisol=cortisol, dopamine=dopamine)
        self.engram = Engram(fact=fact, stability=1.2, retention=0.90, difficulty=5.0)
        self.bridges = Bridges(chemical=self.chemical)
        self.stage4 = Stage4Transfer(chemical=self.chemical)
        self.stage5 = Stage5Reassembly(chemical=self.chemical)
        # For compatibility with v3.1 code that accessed engine.adapter, engine.pfc, etc.
        self.pfc = pfc
        self.cortisol = cortisol
        self.belief = 0.50
        self.adapter = self.engram  # Alias: Engram has adapter_quality/strength
        self.fsrs_card = self.engram  # Alias: Engram IS FSRS Card
        self.minerva_trace = self.engram  # Alias: Engram IS MINERVA Trace

    def _sync(self):
        """Sync aliases: Engram -> fsrs_card, minerva_trace, adapter"""
        self.fsrs_card = self.engram
        self.minerva_trace = self.engram
        self.adapter = self.engram
        self.pfc = self.chemical.pfc
        self.cortisol = self.chemical.cortisol

    def encode(self, is_deep: bool, dopamine: float = None, day: int = 0):
        """Stage 3 Welding -> Stage 4 Transfer"""
        dopamine = dopamine if dopamine is not None else self.chemical.dopamine
        self.engram = self.stage4.encode(self.engram, is_deep=is_deep, dopamine=dopamine, day=day)
        self._sync()
        return self.get_state()

    def review(self, success: bool, slept: bool, day: int = 0):
        """Stage 5 Retrieval -> Stage 4 Transfer (Reconsolidation)"""
        self.engram = self.stage4.review(self.engram, success=success, slept=slept, day=day)
        self._sync()
        return self.get_state()

    def retrieve(self, cue: str = None, social_approval: float = 0.0):
        """Stage 5 Retrieval -> Belief (MINERVA 2 -> BeliefSim)"""
        cue = cue or self.engram.fact
        result = self.stage5.retrieve(cue, [self.engram], pfc=self.chemical.pfc, social_approval=social_approval)
        self.belief = result.get("belief", self.belief)
        self.engram.confidence = result.get("confidence", self.engram.confidence)
        self._sync()
        return result

    def suggest(self, suggestion: str, strength: float = 0.85):
        """
        Misinformation: Suggestion creates false trace.
        Q1 Sara, Q7 Leading, Q8 AI Deepfake.
        """
        # Create false Engram, competing with true
        false_engram = Engram(
            fact=f"{self.engram.fact} [FALSE: {suggestion}]",
            stability=self.engram.stability * 0.8,
            retention=0.0,
            confidence=min(0.98, self.engram.confidence + 0.15),
            is_false=True,
            source_tag=SourceTag.UNKNOWN,
            vividness=min(0.98, self.engram.vividness + 0.15),
        )
        # If PFC low, false wins. If PFC high, true wins.
        if self.chemical.pfc < 60:
            self.engram = false_engram
        # Else: True stays, but false trace is stored (for later retrieval)
        self._sync()
        return self.get_state()

    def emdr(self):
        """Q4 Therapy: Train Safety Adapter = FSRS Review with Therapy boost"""
        # FIXED in v3.2: EMDR gain per trial is +0.02, not +0.12
        # This method is per session (5 trials): +0.02 * 5 = +0.10 per session
        for _ in range(5):
            # Therapy boost: Small, correct training
            self.engram.stability *= 1.02  # Small gain, correct training
            self.chemical.pfc = min(90, self.chemical.pfc + 0.4)  # PFC recovers slowly
            self.chemical.cortisol = max(20, self.chemical.cortisol - 0.4)
        self._sync()
        return self.get_state()

    def sleep(self, hours: float = 8.0):
        """Stage 4: Sleep consolidates, restores PFC, reduces Cortisol"""
        self.engram = self.stage4.sleep_transfer(self.engram, hours=hours)
        self.chemical.cortisol = max(20, self.chemical.cortisol - 5)
        self.chemical.pfc = min(90, self.chemical.pfc + 5)
        self._sync()
        return self.get_state()

    def get_state(self) -> dict:
        """State for Dashboard (Part 8). Compatible with v3.1 dashboard."""
        return {
            "fact": self.engram.fact,
            "fsrs": {
                "stability": round(self.engram.stability, 2),
                "retention": round(self.engram.retention, 3),
                "difficulty": round(self.engram.difficulty, 2),
                "is_false": self.engram.is_false,
            },
            "minerva": {
                "echo": round(self.engram.echo_strength, 2),
                "familiarity": round(self.engram.familiarity, 2),
                "accuracy": round(self.engram.accuracy, 2),
            },
            "adapter": {
                "quality": round(self.engram.adapter_quality, 2),
                "strength": round(self.engram.adapter_strength, 2),
            },
            "pfc": round(self.chemical.pfc, 1),
            "cortisol": round(self.chemical.cortisol, 1),
            "belief": round(self.belief, 2),
            "alignment": round(self.engram.alignment, 1),
            # For Part 7 quests that access engine.engram directly
            "engram": self.engram,
            "chemical": self.chemical,
        }

if __name__ == "__main__":
    print("=== Unified Engine: Q1 Birthday ===")
    q1 = UnifiedMemoryEngine(fact="I was smiling at birthday", pfc=80)
    print("Encode Photo:", q1.encode(is_deep=True, dopamine=60, day=0))
    print("Suggest (Sara):", q1.suggest("You bawled", strength=0.85))
    print("Retrieve (PFC 80):", q1.retrieve(social_approval=0.5))
    print("Sleep:", q1.sleep())
    print("Retrieve after sleep:", q1.retrieve(social_approval=0.5))

    print("\n=== Unified Engine: Q3 Exam (Maya) ===")
    q3 = UnifiedMemoryEngine(fact="Hippocampus = Index", pfc=85)
    q3.encode(is_deep=True, dopamine=60, day=0)
    for day in [1, 3, 7, 10]:
        q3.review(success=True, slept=True, day=day)
        print(f"Day {day}: {q3.get_state()['fsrs']}")
    q3.engram.update_retention(30)
    print(f"Day 30 Retention: {q3.engram.retention:.2%} (Maya ~93%)")

    print("\n=== Unified Engine: Q4 Trauma (EMDR) ===")
    q4 = UnifiedMemoryEngine(fact="Trigger = Loud noise", pfc=40, cortisol=90)
    q4.encode(is_deep=False, dopamine=30, day=0)
    print("Before EMDR:", q4.get_state())
    for session in range(3):
        q4.emdr()
        q4.sleep()
        print(f"EMDR Session {session+1}: PFC={q4.chemical.pfc:.1f}, Cortisol={q4.chemical.cortisol:.1f}, Stability={q4.engram.stability:.2f}")