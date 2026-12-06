"""
quests/quest7_child.py — Q7 Child Witness
Question: How should we interview a child witness?
Maps to: S3 Stage 3 + S4 Bridge 6, S6 Glitch 4, T2
Adapter: q7_leading-to-imagination (From) vs q7_question-to-memory (To)
Repo: MINERVA 2 + BeliefSim
"""

import sys
sys.path.append("src/integration")
from unified_engine import UnifiedMemoryEngine

class ChildQuest:
    def __init__(self, age: int = 7, seed: int = 42):
        self.age = age
        self.pfc = 30 if age < 10 else 50
        self.susceptibility = 0.90 if age < 10 else 0.70
        self.engine = UnifiedMemoryEngine(fact="What happened at school?", pfc=self.pfc)

    def open_question(self):
        print("=== TURN 0: Open Question (Good Interview) ===")
        print(f"  Interviewer: 'Tell me what happened.' (Open, no suggestion)")
        print(f"  → Adapter: question-to-memory (To) — Child retrieves own trace")
        print(f"  → No suggestion, no From adapter interference")
        self.engine.encode(is_deep=True, dopamine=50, day=0)
        print(f"  Engram: Stability={self.engine.engram.stability:.1f}, Confidence={self.engine.engram.confidence:.2f}")

    def leading_question(self):
        print("\n=== TURN 1: Leading Question (Bad Interview) ===")
        print(f"  Interviewer: 'Did the man touch you with his red hat?' (Leading, contains detail)")
        print(f"  → Adapter: leading-to-imagination (From) — Adult words -> Child imagination")
        print(f"  → Authority = Dopamine: Adult = Trusted suggester -> DA Burst -> Welding")
        print(f"  → PFC {self.pfc} (Immature) cannot distinguish Perceived vs Imagined")
        print(f"  → Susceptibility {self.susceptibility:.2f} (High) -> Suggestion accepted")
        self.engine.suggest("Man with red hat touched me", strength=0.90)
        print(f"  → False trace welded: 'Red hat' (was never there) -> Hebbian welding of imagined firing")
        print(f"  → S6 Glitch 4: Children's Suggestibility + Imagination Inflation")

    def repeated_questioning(self, n: int = 3):
        print(f"\n=== TURN 2: Repeated Questioning (x{n}) ===")
        print(f"  Interviewer asks same leading question {n} times, over 3 days.")
        print(f"  → Each repetition = Reconsolidation Window Opens -> False trace re-welds")
        print(f"  → Each repetition = Testing Effect in reverse: Retrieval strengthens FALSE trace")
        for i in range(n):
            self.engine.review(success=True, slept=True, day=i)
            print(f"  Repetition {i+1}: False trace Stability ↑, Confidence ↑, Source Tag further lost")

    def run(self, interview_type: str = "open"):
        print(f"=== QUEST 7: CHILD WITNESS (Age {self.age}) ===")
        print(f"Question: How should we interview a child witness?")
        if interview_type == "open":
            self.open_question()
            print("\n=== Q7 VERDICT: WIN ===")
            print("Lesson: Open questions only. No leading, no repetition, no authority pressure.")
            print("Unlock: T2 Prefrontal Inspector (for interviewer, not child)")
            return "WIN"
        else:
            self.open_question()
            self.leading_question()
            self.repeated_questioning(n=3)
            print("\n=== Q7 VERDICT: LOSE ===")
            print("Lesson: Leading + Repetition + Authority = False Memory implanted, not recovered.")
            print("This is Memory Wars: Therapy / Interview can implant, not just recover.")
            return "LOSE"

if __name__ == "__main__":
    print("--- Path A: Open Questions (Good) ---")
    q7_a = ChildQuest(age=7)
    q7_a.run(interview_type="open")
    print("\n" + "="*72 + "\n")
    print("--- Path B: Leading Questions (Bad) ---")
    q7_b = ChildQuest(age=7)
    q7_b.run(interview_type="leading")