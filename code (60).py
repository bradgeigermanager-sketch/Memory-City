"""
quests/quest2_keys.py — Q2 Lost Keys
Question: Will you remember keys when you leave?
Maps to: S3 Stage 1+5, S4 Bridge 3, S7 Fix Prospective, T5
Adapters: q2_cue-to-action (To), q2_intention-to-cue (From)
Repo: CogMem + FSRS
"""

import sys
sys.path.append("src/core")
sys.path.append("src/integration")
sys.path.append("src/fixes")
from unified_engine import UnifiedMemoryEngine
from fixes import prospective
import random

class LostKeysQuest:
    def __init__(self, seed: int = 42, player_name: str = "Player"):
        random.seed(seed)
        self.engine = UnifiedMemoryEngine(fact="Keys go on hook by door", pfc=80)
        self.monitoring_load = 60.0
        self.link = 15.0
        self.automaticity = 0.0

    def vague_intention(self):
        print("=== TURN 0: Vague Intention ===")
        print(f"  'I need to remember my keys' — No cue, no action, no simulation")
        print(f"  Link={self.link:.1f} (<60 threshold), Monitoring Load={self.monitoring_load:.1f}")
        print(f"  → Vague intention does NOT create a trace. It creates load.")
        return self.engine.get_state()

    def distraction(self):
        print("\n=== TURN 1: Distraction (Stage 2 Overload) ===")
        print(f"  Phone buzzes, bag, coat, coffee — Workbench overloaded (4 lanes full)")
        print(f"  Monitoring Load 60 -> 85, PFC 80 -> 60")
        self.monitoring_load = 85
        self.engine.chemical.pfc = 60
        print(f"  → Prospective memory fails not because you forgot WHAT, but because you missed WHEN.")
        print(f"  → Q2 Lesson: Prospective fails on WHEN, not WHAT.")

    def implementation_intention(self, use_ii: bool = True):
        print(f"\n=== TURN 2: Implementation Intention? {use_ii} ===")
        if not use_ii:
            print(f"  No II: Link stays 15, Monitoring stays 85")
            print(f"  → You leave, lock door, realize: Keys inside. LOSE.")
            self.link = 15
            return False
        else:
            print(f"  II: 'IF I touch door handle, THEN I grab keys from hook'")
            print(f"  → Cue = Door Handle (Distinctive, Salience 90)")
            print(f"  → Action = Grab Keys (Specific)")
            print(f"  → Simulation: Vividly imagine touching handle, seeing hook, grabbing keys")
            result = prospective(cue_distinctiveness=90, vividness=80, dopamine=60)
            self.link = result["link"]
            self.automaticity = result["automaticity"]
            self.monitoring_load = result["monitoring_load"]
            print(f"  Link = (80*0.5) + (90*0.3) + (60*0.2) = {self.link:.1f}")
            print(f"  Automaticity={self.automaticity:.1f}, Monitoring Load={self.monitoring_load:.1f} (PFC freed)")
            print(f"  → Adapter: intention-to-cue (From) trained — now outcompetes vague intention")
            self.engine.review(success=True, slept=True, day=0)
            return True

    def door_handle_cue(self):
        print("\n=== TURN 3: Door Handle Cue (Stage 5) ===")
        print(f"  You touch door handle...")
        if self.link > 60:
            print(f"  → Link {self.link:.1f} > 60 threshold → Automatic Retrieval (0 AP)")
            print(f"  → CA3 Pattern Completion: Handle -> Hook -> Keys")
            print(f"  → Dopamine +30 (Positive Prediction Error, Loop 1) — 'I remembered!'")
            self.engine.chemical.pfc = min(90, self.engine.chemical.pfc + 5)
            return True
        else:
            print(f"  → Link {self.link:.1f} < 60 → Fail, Monitoring collapses, Cortisol ↑")
            self.engine.chemical.cortisol = min(100, self.engine.chemical.cortisol + 20)
            return False

    def run(self, use_ii: bool = True):
        print("=== QUEST 2: LOST KEYS ===")
        print("Question: Will you remember keys when you leave?")
        self.vague_intention()
        self.distraction()
        has_ii = self.implementation_intention(use_ii=use_ii)
        success = self.door_handle_cue() if has_ii else False
        if success:
            print("\n=== Q2 VERDICT: WIN ===")
            print("Unlock: T5 Striatum Casino (Habit Highway)")
            print("Lesson: Specifying cue + action + vivid simulation beats repeating intention.")
            return "WIN"
        else:
            print("\n=== Q2 VERDICT: LOSE ===")
            print("Lesson: Vague intention = High Monitoring Load = Prospective Fail")
            return "LOSE"

if __name__ == "__main__":
    print("--- Path A: With Implementation Intention ---")
    q2_a = LostKeysQuest()
    q2_a.run(use_ii=True)
    print("\n" + "="*72 + "\n")
    print("--- Path B: Without Implementation Intention ---")
    q2_b = LostKeysQuest()
    q2_b.run(use_ii=False)