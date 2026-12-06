"""
main.py — Run All Quests in Order, With Tech Tree Progression
Order: Q1 -> Q2 -> Q3 -> Q4 -> Q5 -> Q6 -> Q7 -> Q8
Each quest's result affects next quest via Game (PFC, Cortisol, Adapter Boost).
Win = Alignment High in 3+ Quests
"""

import sys
sys.path.append("src/core")
sys.path.append("src/engine")
sys.path.append("src/quests")
sys.path.append("src/tech_tree")
from game import Game
from tech_tree import show_tree
from quest1_birthday import BirthdayQuest
from quest2_keys import LostKeysQuest
from quest3_exam import ExamQuest
from quest4_trauma import TraumaQuest
from quest5_collective import CollectiveQuest
from quest6_aging import AgingQuest
from quest7_child import ChildQuest
from quest8_deepfake import DeepfakeQuest

def main():
    print("="*72)
    print("  MEMORY CITY — FULL GAME")
    print("  Q1 -> Q2 -> Q3 -> Q4 -> Q5 -> Q6 -> Q7 -> Q8")
    print("  Win = Alignment High in 3+ Quests, Tech Tree Unlocks Persist")
    print("="*72)
    game = Game("Maya")

    print("\n" + "#"*72 + "\n# QUEST 1: BIRTHDAY\n" + "#"*72)
    q1 = BirthdayQuest(seed=42)
    q1_result = q1.run(sleep=True)
    game.record_result("Q1", q1_result, ["T2 Prefrontal Inspector"] if q1_result == "WIN" else None)
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 2: LOST KEYS\n" + "#"*72)
    q2 = LostKeysQuest(seed=42)
    q2_result = q2.run(use_ii=True)
    game.record_result("Q2", q2_result, ["T5 Striatum Casino"] if q2_result == "WIN" else None)
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 3: EXAM\n" + "#"*72)
    q3 = ExamQuest(seed=42)
    maya, leo = q3.run(verbose=True)
    game.record_result("Q3", "WIN", ["T1 Hippocampus Index"])
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 4: TRAUMA STORM\n" + "#"*72)
    q4 = TraumaQuest(seed=42)
    q4_result = q4.run(therapy_type="emdr", sessions=6)
    game.record_result("Q4", q4_result, ["T3 Amygdala Tagger"] if q4_result == "WIN" else None)
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 5: COLLECTIVE DELUSION\n" + "#"*72)
    q5 = CollectiveQuest(n_agents=7, seed=42)
    q5_result = q5.run(intervention="corroboration", turns=5)
    game.record_result("Q5", q5_result, ["T2 Prefrontal Inspector"] if q5_result == "WIN" else None)
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 6: AGING CITY\n" + "#"*72)
    q6 = AgingQuest(age=75, seed=42)
    q6_result = q6.run()
    game.record_result("Q6", q6_result, ["T1 Hippocampus Index"] if q6_result == "WIN" else None)
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 7: CHILD WITNESS\n" + "#"*72)
    q7 = ChildQuest(age=7)
    q7_result = q7.run(interview_type="open")
    game.record_result("Q7", q7_result, ["T2 Prefrontal Inspector"] if q7_result == "WIN" else None)
    game.show_player()

    print("\n" + "#"*72 + "\n# QUEST 8: AI DEEPFAKE\n" + "#"*72)
    q8 = DeepfakeQuest(media_type="video")
    q8_result = q8.run()
    game.record_result("Q8", q8_result, ["T2 Prefrontal Inspector"] if q8_result == "WIN" else None)
    game.show_player()

    print("\n" + "="*72 + "\n  FINAL RESULTS\n" + "="*72)
    game.show_player()
    show_tree(unlocked=game.player.unlocked_tech)
    print(f"\n  Game Win? {game.check_win()}")
    print(f"  Win Condition: 4+ Quests, 3+ Wins, Alignment High")
    print(f"  You win by alignment, not perfect memory.")
    print("="*72)

if __name__ == "__main__":
    main()