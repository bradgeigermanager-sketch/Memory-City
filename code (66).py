"""
quests/quest8_deepfake.py — Q8 AI Deepfake
Question: Did AI create a false memory?
Maps to: S3 Stage 5, S4 Bridge 3+6, S6 Glitch 2, T2
Adapter: q8_ai-image-to-memory (To)
Repo: BeliefSim + Simulacra
"""

import sys
sys.path.append("src/integration")
from unified_engine import UnifiedMemoryEngine

class DeepfakeQuest:
    def __init__(self, media_type: str = "video", seed: int = 42):
        self.media_type = media_type
        self.vividness = {"image": 0.70, "video": 0.90, "chatbot": 0.60}[media_type]
        self.false_memory_multiplier = {"image": 1.5, "video": 2.05, "chatbot": 3.0}[media_type]
        self.engine = UnifiedMemoryEngine(fact="Did I go to beach with dog?", pfc=80)
        self.pfc = 80

    def show_ai_media(self):
        print(f"=== TURN 0: AI {self.media_type.upper()} (Vivid Cue) ===")
        print(f"  AI shows you: 'Here's you at beach with dog, last summer' (AI-generated, never happened)")
        print(f"  Vividness: {self.vividness:.2f} (Video > Image > Text)")
        print(f"  False Memory Multiplier: {self.false_memory_multiplier:.2f}x control (from S6 Glitch 2)")
        print(f"  → Adapter: ai-image-to-memory (To) — Vivid cue drives CA3 Pattern Completion")
        print(f"  → CA3 fills in: 'I can see sand, dog, sun — I must have been there'")
        print(f"  → Vividness is NOT Accuracy. AI can be vivid and false.")
        self.engine.encode(is_deep=False, dopamine=70, day=0)

    def chatbot_suggestion(self):
        if self.media_type != "chatbot":
            return
        print("\n=== TURN 1: Conversational AI Suggester ===")
        print(f"  Chatbot: 'You told me you went to beach with dog, remember? Tell me more.'")
        print(f"  → Adapter: suggestion-to-imagination (From) — Trusted suggester during labile window")
        print(f"  → Chatbot is trusted (like Sara, like adult authority) -> DA Burst -> Welding")
        print(f"  → >3x false memories vs control (S6 Glitch 2)")
        self.engine.suggest("I went to beach with dog", strength=0.90)

    def suggest_false(self):
        print(f"\n=== TURN 1: Suggestion Welds False Trace ===")
        print(f"  AI {self.media_type} + Suggestion -> Imagination fires -> Hebbian welding")
        print(f"  → False trace: 'Beach with dog' — Strength grows with each retelling")
        self.engine.suggest("Beach with dog, last summer", strength=0.85)
        print(f"  → Multiplier {self.false_memory_multiplier:.2f}x: False trace is {self.false_memory_multiplier:.2f}x more likely than control")

    def check_source(self):
        print("\n=== TURN 2: Source Check (Bridge 6) ===")
        print(f"  Question: 'Where did this memory come from? Photo? AI? Told? Imagined?'")
        print(f"  PFC {self.pfc} — Can you distinguish AI-generated from Perceived?")
        source_score = self.pfc - 10 - 20
        print(f"  Source Score = {self.pfc} - 10 - 20 = {source_score:.1f}")
        if source_score > 60:
            print(f"  → Source PASS: 'This is AI-generated, not a memory. I don't believe it.'")
            print(f"  → Nonbelieved Memory: Vivid but Not Believed (Healthiest)")
            return "WIN"
        elif source_score > 40:
            print(f"  → Source PARTIAL: 'Maybe AI, maybe real? Not sure.'")
            return "DRAW"
        else:
            print(f"  → Source FAIL: 'I remember beach with dog vividly, must be real.'")
            print(f"  → False Memory Locked. AI image becomes 'memory.'")
            return "LOSE"

    def run(self):
        print(f"=== QUEST 8: AI DEEPFAKE ({self.media_type.upper()}) ===")
        print(f"Question: Did AI create a false memory?")
        self.show_ai_media()
        if self.media_type == "chatbot":
            self.chatbot_suggestion()
        self.suggest_false()
        result = self.check_source()
        print(f"\n=== Q8 VERDICT: {result} ===")
        if result == "WIN":
            print("Lesson: Check source: 'Was this AI-generated?' beats 'Is it vivid?'")
            print("Fix: Label AI media, corroborate with real photos, source questions (T2)")
        else:
            print("Lesson: Vivid AI cue + Trust + Labile Window = False Memory Implanted")
        return result

if __name__ == "__main__":
    for media in ["image", "video", "chatbot"]:
        print(f"\n{'='*72}")
        print(f"--- Media: {media.upper()} ---")
        q8 = DeepfakeQuest(media_type=media)
        q8.run()