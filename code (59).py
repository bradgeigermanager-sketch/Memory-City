"""
quests/quest1_birthday.py — Q1 Birthday Party
Question: Were you happy or upset at your birthday?
Maps to: S3 Stage 5, S4 Bridge 6, S6 Glitch 2, T2
Adapters: q1_photo-to-memory (High Q 0.80, Low S 0.60) vs q1_suggestion-to-imagination (Low Q 0.40, High S 0.85)
Repo: MINERVA 2 + BeliefSim + Misinformation Multi-Agent
"""

import sys
sys.path.append("src/core")
sys.path.append("src/integration")
sys.path.append("src/translation")
sys.path.append("src/fixes")
from types import Engram, ChemicalState
from unified_engine import UnifiedMemoryEngine
from translation_engine import TranslationEngine
from fixes import corroboration

class BirthdayQuest:
    """Q1 — Full quest with all turns. Alias: BirthdayParty for backward compat."""

    def __init__(self, seed: int = 42, player_name: str = "Player"):
        self.seed = seed
        self.player_name = player_name
        self.engine = UnifiedMemoryEngine(fact="I was smiling at birthday", pfc=80, cortisol=20)
        self.translation = TranslationEngine()
        self.photo_adapter = self.translation.get("q1_photo-to-memory")
        self.suggestion_adapter = self.translation.get("q1_suggestion-to-imagination")
        self.result = None

    def turn0_photo(self):
        print("=== TURN 0: Photo (True Trace) ===")
        print(f"  Photo: You smiling at birthday, clown in background")
        print(f"  → Stage 3 Welding: Deep encoding (you were there), Ca2+ 70, Stability 1.2")
        self.engine.encode(is_deep=True, dopamine=60, day=0)
        print(f"  Photo Adapter: Q={self.photo_adapter.quality:.2f}, S={self.photo_adapter.strength:.2f} (High Q, Low S)")
        print(f"  Engram: Stability={self.engine.engram.stability:.1f}, Confidence={self.engine.engram.confidence:.2f}")
        return self.engine.get_state()

    def turn1_suggestion(self):
        print("\n=== TURN 1: Sara Suggests (False Trace) ===")
        print(f"  Sara: 'You bawled when the clown scared you!'")
        print(f"  → Suggestion Adapter: Q={self.suggestion_adapter.quality:.2f}, S={self.suggestion_adapter.strength:.2f} (Low Q, High S)")
        print(f"  → Reconsolidation Window Opens: Trace labile, suggestion welds in")
        # Suggestion interferes with Photo
        self.translation.interfere("q1_photo-to-memory", "q1_suggestion-to-imagination", strength=0.5)
        print(f"  → Suggestion interferes: Photo Q {0.80:.2f} -> {self.photo_adapter.quality:.2f} (degraded)")
        self.engine.suggest("You bawled", strength=0.85)
        print(f"  False Trace: 'I cried at birthday' — Stability similar, Confidence ↑")
        print(f"  Engram Is False? {self.engine.engram.is_false} (PFC 80 still holds True, but False trace is stored)")
        return self.engine.get_state()

    def turn2_rehearsal(self, times: int = 3):
        print(f"\n=== TURN 2: Rehearsal (x{times}) ===")
        print(f"  You retell 'I cried' {times} times to friends. Each retelling = Retrieval + Reconsolidation.")
        print(f"  → False trace gets stronger each time (Testing Effect in reverse)")
        for i in range(times):
            self.engine.review(success=True, slept=False, day=i+1)
            print(f"    Retelling {i+1}: False Stability ↑, Confidence ↑")
        print(f"  → Vividness ↑, Familiarity ↑, Source Tag further lost")
        return self.engine.get_state()

    def turn3_sleep(self, sleep: bool = True):
        print(f"\n=== TURN 3: Sleep? {sleep} ===")
        if sleep:
            print(f"  You sleep 8h: Protein for Late LTP, PFC restored 80 -> 85, Cortisol 20 -> 15")
            self.engine.sleep(hours=8.0)
            print(f"  → Sleep consolidates BOTH traces, but PFC is restored, so Inspector can now check source")
        else:
            print(f"  No sleep: PFC 80 -> 50, Cortisol 20 -> 60, Inspector offline")
            self.engine.chemical.pfc = 50
            self.engine.chemical.cortisol = 60
        return self.engine.get_state()

    def turn4_recall(self, social_approval: float = 0.5):
        print("\n=== TURN 4: Recall (Stage 5) ===")
        print(f"  Question: 'Were you happy or upset at your birthday?'")
        print(f"  PFC={self.engine.chemical.pfc:.0f}, Cortisol={self.engine.chemical.cortisol:.0f}, Social Approval={social_approval:.1f}")
        result = self.engine.retrieve(cue="birthday", social_approval=social_approval)
        print(f"  Retrieved: {result['engram'].fact}")
        print(f"  Echo={result['echo']:.2f}, Confidence={result['confidence']:.2f}, Belief={result['belief']:.2f}")
        print(f"  Alignment={result['alignment']:.1f}, Outcome={result['outcome']}")
        print(f"  Source Tag: {result['engram'].source_tag}")
        return result

    def turn5_confrontation(self):
        print("\n=== TURN 5: Confrontation (Photo Shown Again) ===")
        print(f"  Friend shows photo: You smiling, not crying.")
        print(f"  → Corroboration: Photo (High Q) vs Memory (Low Q, High S)")
        corr = corroboration(has_photo=True, has_witness=True, has_document=False, source_question_asked=True)
        print(f"  Corroboration: {corr['description']}, Source Boost +{corr['source_boost']}")
        # If PFC high, photo wins. If PFC low, suggestion wins.
        if self.engine.chemical.pfc > 60:
            print(f"  → PFC {self.engine.chemical.pfc:.0f} > 60: Photo wins, Inspector catches error")
            print(f"  → Nonbelieved Memory: 'I see photo of smiling, but I still feel like I cried'")
            print(f"  → This is DRAW (Nonbelieved) — Vivid but Not Believed. Healthiest outcome if false trace already welded.")
            self.result = "DRAW"
        else:
            print(f"  → PFC {self.engine.chemical.pfc:.0f} < 60: Suggestion wins, Photo dismissed as 'Maybe that's not me'")
            print(f"  → Delusion: 'I cried, photo must be wrong'")
            self.result = "LOSE"
        print(f"\n=== Q1 VERDICT: {self.result} ===")
        if self.result == "DRAW":
            print("Lesson: Vividness ≠ Accuracy. Photo beats Suggestion when PFC is restored (Sleep + Corroboration).")
            print("Unlock: T2 Prefrontal Inspector (partial) — Adapter quality +0.02")
        else:
            print("Lesson: Suggestion (High Strength) beats Photo (High Quality) when PFC is offline.")
        return self.result

    def run(self, sleep: bool = True, rehearsals: int = 3, social_approval: float = 0.5):
        print("=== QUEST 1: BIRTHDAY PARTY ===")
        print("Question: Were you happy or upset at your birthday?")
        self.turn0_photo()
        self.turn1_suggestion()
        self.turn2_rehearsal(times=rehearsals)
        self.turn3_sleep(sleep=sleep)
        self.turn4_recall(social_approval=social_approval)
        return self.turn5_confrontation()

# Alias for backward compat with v2.1
BirthdayParty = BirthdayQuest

if __name__ == "__main__":
    print("--- Path A: Sleep (PFC Restored) -> DRAW (Nonbelieved) ---")
    q1_a = BirthdayQuest()
    q1_a.run(sleep=True)
    print("\n" + "="*72 + "\n")
    print("--- Path B: No Sleep (PFC Offline) -> LOSE (Delusion) ---")
    q1_b = BirthdayQuest()
    q1_b.run(sleep=False)