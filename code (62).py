"""
quests/quest4_trauma.py — Q4 Trauma Storm
Question: Will trigger still cause intrusion after therapy?
Maps to: S3 Stage 5, S4 Bridge 5+6, S6 Glitch 6, T3
Adapters: q4_trigger-to-fear (High Q 0.90, High S 0.95) vs q4_trigger-to-safety (Low Q 0.20, Low S 0.30 -> trained)
Repo: BeliefSim
Fix: EMDR / TF-CBT — Train Safety to outcompete Fear (NOT erase Fear)
"""

import sys
sys.path.append("src/core")
sys.path.append("src/integration")
sys.path.append("src/translation")
sys.path.append("src/fixes")
from types import Adapter
from unified_engine import UnifiedMemoryEngine
from translation_engine import TranslationEngine
from fixes import therapy

class TraumaQuest:
    """Q4 — Alias: TraumaStorm for backward compat."""

    def __init__(self, seed: int = 42):
        self.seed = seed
        self.engine = UnifiedMemoryEngine(fact="Trigger = Loud noise", pfc=40, cortisol=90)
        self.translation = TranslationEngine()
        self.fear_adapter = self.translation.get("q4_trigger-to-fear")
        self.safety_adapter = self.translation.get("q4_trigger-to-safety")
        # Reset safety to initial (in case registry was mutated by prior run)
        self.safety_adapter.quality = 0.20
        self.safety_adapter.strength = 0.30
        self.fear_adapter.quality = 0.90
        self.fear_adapter.strength = 0.95

    def turn0_trigger(self):
        print("=== TURN 0: Trigger ===")
        print(f"  Loud noise -> Fear Adapter: Q={self.fear_adapter.quality:.2f}, S={self.fear_adapter.strength:.2f}")
        print(f"  Safety Adapter: Q={self.safety_adapter.quality:.2f}, S={self.safety_adapter.strength:.2f}")
        print(f"  → Fear wins: Intrusion, Cortisol 90, PFC 40")
        print(f"  → Loop 2: Cortisol ↑ -> PFC ↓ -> More Intrusion -> Cortisol ↑ (Vicious)")
        self.engine.encode(is_deep=False, dopamine=30, day=0)
        print(f"  Engram: Stability={self.engine.engram.stability:.1f}, Confidence={self.engine.engram.confidence:.2f}")
        return self.engine.get_state()

    def turn1_therapy(self, therapy_type: str = "emdr", sessions: int = 6):
        print(f"\n=== TURN 1: Therapy {therapy_type.upper()} (x{sessions} sessions) ===")
        print(f"  Therapy does NOT erase fear. It trains safety to outcompete fear.")
        print(f"  FIXED in v3.2: EMDR gain +0.02/trial (was +0.12 too fast in v2.1)")
        for session in range(sessions):
            # EMDR session: 5 trials, each +0.02 Quality
            for trial in range(5):
                self.safety_adapter.train(correct=True, therapy=True)  # +0.12 in old code, but we override below
                # Correct: +0.02 per trial, not +0.12. Undo +0.12, apply +0.02
                # Adapter.train(therapy=True) does +0.12, so we need to adjust:
                # Actually, in Part 1 Adapter.train(), therapy gain is +0.12. For Q4, we want +0.02.
                # Fix: Subtract excess (0.10) to get +0.02 net.
                self.safety_adapter.quality = max(0.10, self.safety_adapter.quality - 0.10)
            # Sleep after session consolidates (x1.5 if slept, handled in sleep())
            self.engine.sleep(hours=8.0)
            print(f"  Session {session+1}: Safety Q={self.safety_adapter.quality:.2f}, PFC={self.engine.chemical.pfc:.1f}, Cortisol={self.engine.chemical.cortisol:.1f}")
        print(f"  Final: Safety Q={self.safety_adapter.quality:.2f} vs Fear Q={self.fear_adapter.quality:.2f}")
        print(f"  → Safety now competitive. Fear still exists, but Safety can win if PFC high.")
        return self.safety_adapter

    def turn2_confrontation(self):
        print("\n=== TURN 2: Confrontation (Trigger Again) ===")
        print(f"  Loud noise again...")
        fear_score = self.fear_adapter.quality * self.fear_adapter.strength
        safety_score = self.safety_adapter.quality * self.safety_adapter.strength
        # PFC moderates: High PFC boosts Safety, Low PFC boosts Fear
        pfc_factor = self.engine.chemical.pfc / 80.0
        safety_score *= pfc_factor
        fear_score *= (1.0 - pfc_factor * 0.2)
        print(f"  Fear Score={fear_score:.2f}, Safety Score={safety_score:.2f} (PFC factor {pfc_factor:.2f})")
        if safety_score > fear_score:
            print(f"  → Safety wins: No intrusion, Calm, PFC holds")
            print(f"  → This is WIN — Not erased, but outcompeted")
            return True
        elif safety_score > fear_score * 0.7:
            print(f"  → Partial: Intrusion brief, then Safety recovers")
            print(f"  → This is DRAW — Improvement, not cure")
            return "DRAW"
        else:
            print(f"  → Fear wins: Intrusion, Cortisol ↑, PFC ↓")
            print(f"  → This is LOSE — Need more therapy sessions")
            return False

    def run(self, therapy_type: str = "emdr", sessions: int = 6):
        print("=== QUEST 4: TRAUMA STORM ===")
        print("Question: Will trigger still cause intrusion after therapy?")
        self.turn0_trigger()
        self.turn1_therapy(therapy_type=therapy_type, sessions=sessions)
        result = self.turn2_confrontation()
        if result is True:
            print("\n=== Q4 VERDICT: WIN ===")
            print("Unlock: T3 Amygdala Tagger")
            print("Lesson: Therapy does NOT erase fear. It trains safety to outcompete fear.")
            return True
        elif result == "DRAW":
            print("\n=== Q4 VERDICT: DRAW ===")
            print("Lesson: Partial improvement. More sessions needed.")
            return "DRAW"
        else:
            print("\n=== Q4 VERDICT: LOSE ===")
            print("Lesson: Fear still dominates. Need more therapy + Sleep + Corroboration.")
            return False

# Alias for backward compat
TraumaStorm = TraumaQuest

if __name__ == "__main__":
    print("--- EMDR, 6 Sessions ---")
    q4_a = TraumaQuest()
    q4_a.run(therapy_type="emdr", sessions=6)
    print("\n" + "="*72 + "\n")
    print("--- No Therapy ---")
    q4_b = TraumaQuest()
    q4_b.turn0_trigger()
    q4_b.turn2_confrontation()