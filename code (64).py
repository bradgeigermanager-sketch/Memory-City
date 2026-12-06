"""
quests/quest6_aging.py — Q6 Aging City
Question: Are older eyewitnesses unreliable?
Maps to: S3 Stage 2+4+5, S6 Glitch 5, T1+T2
Adapter: q6_similar-to-distinct (Pattern Separation)
Repo: CogMem + MINERVA 2
"""

import sys
sys.path.append("src/integration")
from unified_engine import UnifiedMemoryEngine
import random

class AgingQuest:
    def __init__(self, age: int = 75, seed: int = 42):
        random.seed(seed)
        self.age = age
        if age < 40:
            self.separation = 0.90
            self.pfc = 85
        elif age < 60:
            self.separation = 0.70
            self.pfc = 70
        else:
            self.separation = 0.50
            self.pfc = 60
        self.engine1 = UnifiedMemoryEngine(fact="Event A: Man in blue jacket, park, Tuesday", pfc=self.pfc)
        self.engine2 = UnifiedMemoryEngine(fact="Event B: Man in blue jacket, park, Thursday", pfc=self.pfc)

    def encode_two_similar(self):
        print(f"=== TURN 0: Encode Two Similar Events (Age {self.age}) ===")
        print(f"  Event A: Man in blue jacket, park, Tuesday")
        print(f"  Event B: Man in blue jacket, park, Thursday")
        print(f"  Pattern Separation (Dentate Gyrus): {self.separation:.2f}")
        print(f"  PFC: {self.pfc:.1f} (Inspector)")
        self.engine1.encode(is_deep=True, dopamine=50, day=0)
        self.engine2.encode(is_deep=True, dopamine=50, day=0)
        print(f"  → If Separation high, A and B stay distinct. If low, they merge.")

    def test_discrimination(self):
        print("\n=== TURN 1: Test Discrimination ===")
        print(f"  Question: Was the man in blue jacket there on Tuesday or Thursday?")
        merged = random.random() > self.separation
        if merged:
            print(f"  → MERGED: A and B merged into one gist: 'Man in blue jacket, park, sometime'")
            print(f"  → Gist wins, Verbatim lost (S2B Gist vs Verbatim)")
            print(f"  → False Alarm: 'He was there both days' (Wrong, but feels true)")
            print(f"  → S6 Glitch 5: Aging Eyewitness — Episodic + Source Binding ↓, Gist preserved")
            self.engine1.suggest("He was there both days", strength=0.70)
            return "MERGED"
        else:
            print(f"  → DISTINCT: A and B kept separate. 'Tuesday: Yes, Thursday: No'")
            print(f"  → Pattern Separation worked. Verbatim preserved.")
            return "DISTINCT"

    def test_strong_trace(self):
        print("\n=== TURN 2: Strong Trace Test ===")
        print(f"  Question: What was your wedding day? (Strong, emotional, well-consolidated)")
        print(f"  → Strong traces stay strong, even in aging. (S6 Glitch 5: Older eyewitness not unreliable)")
        print(f"  → Aging does NOT affect all memories equally. Strong + Emotional = Preserved.")
        print(f"  → Aging affects: Episodic detail, Source binding, Pattern Separation — NOT Gist, NOT Strong traces")
        strong_engine = UnifiedMemoryEngine(fact="Wedding day, strong emotional", pfc=self.pfc)
        strong_engine.encode(is_deep=True, dopamine=90, day=0)
        for _ in range(3):
            strong_engine.review(success=True, slept=True, day=0)
        print(f"  Strong Trace: Stability={strong_engine.engram.stability:.1f}, Retention={strong_engine.engram.retention:.2%} (Preserved)")

    def run(self):
        print(f"=== QUEST 6: AGING CITY (Age {self.age}) ===")
        print(f"Question: Are older eyewitnesses unreliable?")
        self.encode_two_similar()
        result = self.test_discrimination()
        self.test_strong_trace()
        if result == "MERGED":
            print(f"\n=== Q6 VERDICT: DRAW ===")
            print("Lesson: Aging = Pattern Separation ↓ + Gist ↑, NOT total forgetting.")
            print("Fix: Corroboration + Distinctive Cues + Source Questions (T1+T2)")
            return "DRAW"
        else:
            print(f"\n=== Q6 VERDICT: WIN ===")
            print("Lesson: Separation worked. Strong traces preserved.")
            return "WIN"

if __name__ == "__main__":
    print("--- Age 25 (Young) ---")
    q6_young = AgingQuest(age=25, seed=42)
    q6_young.run()
    print("\n" + "="*72 + "\n")
    print("--- Age 75 (Older) ---")
    q6_old = AgingQuest(age=75, seed=42)
    q6_old.run()