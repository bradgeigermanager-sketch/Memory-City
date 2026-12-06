"""
quests/quest3_exam.py — Q3 Exam (Maya vs Leo)
Question: Will you pass the exam in 30 days?
Maps to: S3 Stage 4, S4 Bridge 2, S7 Fix Sleep+Spacing+Testing, T1
Adapter: hippocampus-to-neocortex
Repo: py-fsrs + fsrs-optimizer
"""

import sys
sys.path.append("src/core")
sys.path.append("src/integration")
from unified_engine import UnifiedMemoryEngine
import random

class ExamQuest:
    def __init__(self, seed: int = 42):
        random.seed(seed)
        self.seed = seed

    def run_maya(self, verbose: bool = True) -> dict:
        """Maya: Deep encoding + Spacing + Testing + Sleep"""
        if verbose:
            print("=== MAYA: Deep + Spacing + Testing + Sleep ===")
        engine = UnifiedMemoryEngine(fact="Hippocampus = Index, not Warehouse", pfc=85, cortisol=20)
        engine.encode(is_deep=True, dopamine=60, day=0)
        if verbose:
            print(f"  Day 0: Stability={engine.engram.stability:.2f}, Retention={engine.engram.retention:.2%}")
        for day in [1, 3, 7, 10]:
            engine.review(success=True, slept=True, day=day)
            if verbose:
                print(f"  Day {day}: Review Success + Sleep -> Stability={engine.engram.stability:.2f}, Retention={engine.engram.retention:.2%}, Next={engine.engram.next_review_day}")
        engine.engram.update_retention(30)
        if verbose:
            print(f"  Day 30: Retention={engine.engram.retention:.2%} (Target ~93%), Alignment={engine.engram.alignment:.1f}")
            print(f"  Adapter Quality={engine.engram.adapter_quality:.2f}, Strength={engine.engram.adapter_strength:.2f}")
        return {
            "name": "Maya",
            "stability": engine.engram.stability,
            "retention": engine.engram.retention,
            "alignment": engine.engram.alignment,
            "outcome": "WIN",
        }

    def run_leo(self, verbose: bool = True) -> dict:
        """Leo: Cram + No Sleep + High Cortisol"""
        if verbose:
            print("\n=== LEO: Cram + No Sleep + High Cortisol ===")
        engine = UnifiedMemoryEngine(fact="Hippocampus = Index, not Warehouse", pfc=40, cortisol=85)
        # Cram: Shallow encoding, no sleep, high cortisol
        engine.encode(is_deep=False, dopamine=30, day=10)
        engine.chemical.pfc = 40
        engine.chemical.cortisol = 85
        # Cram: Stability jumps to 4.0 temporarily, but no Late LTP
        engine.engram.stability = 4.0
        engine.engram.confidence = 0.90  # Fluency illusion
        engine.engram.update_retention(10)
        if verbose:
            print(f"  Day 10 Cram: Stability={engine.engram.stability:.1f}, Confidence={engine.engram.confidence:.2f} (Fluency Illusion)")
            print(f"  → Cram creates Binding Error risk: PFC 40 + Cortisol 85 -> 20% False Memory")
        # Binding Error check (20% chance)
        if random.random() < 0.20:
            engine.engram.is_false = True
            from types import SourceTag
            engine.engram.source_tag = SourceTag.UNKNOWN
            engine.engram.retention = 0.0
            if verbose:
                print(f"  → Binding Error: False trace welded — 'Hippocampus = Warehouse' (FALSE)")
        engine.engram.update_retention(30)
        if verbose:
            print(f"  Day 30: Retention={engine.engram.retention:.2%} (Target ~55% or 0% if false), Alignment={engine.engram.alignment:.1f}")
            print(f"  Adapter Quality={engine.engram.adapter_quality:.2f}, Strength={engine.engram.adapter_strength:.2f}")
        return {
            "name": "Leo",
            "stability": engine.engram.stability,
            "retention": engine.engram.retention,
            "alignment": engine.engram.alignment,
            "is_false": engine.engram.is_false,
            "outcome": "LOSE",
        }

    def run(self, verbose: bool = True):
        print("=== QUEST 3: EXAM ===")
        print("Question: Will you pass the exam in 30 days?")
        maya = self.run_maya(verbose=verbose)
        leo = self.run_leo(verbose=verbose)
        print("\n=== Q3 VERDICT ===")
        print(f"  Maya: Retention={maya['retention']:.2%}, Alignment={maya['alignment']:.1f} — WIN (Pass)")
        print(f"  Leo: Retention={leo['retention']:.2%}, Alignment={leo['alignment']:.1f}, False={leo.get('is_false', False)} — LOSE (Fail or False Memory)")
        print("Lesson: Spacing + Testing + Sleep beats Cramming. Testing is reconsolidation with effort.")
        return maya, leo

def run_quest3(seed: int = 42, verbose: bool = True):
    """Backward compat: run_quest3() returns (maya, leo)"""
    quest = ExamQuest(seed=seed)
    return quest.run(verbose=verbose)

if __name__ == "__main__":
    quest = ExamQuest(seed=42)
    quest.run(verbose=True)