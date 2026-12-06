"""
tech_tree/tech_tree.py — S12 Tech Tree: Progression
Each tier repairs one Bridge / Loop / Adapter.
Each tier unlocked by winning a quest.

T1 Hippocampus Index — Q3 — Repairs Stage 4, Bridge 2
T2 Prefrontal Inspector — Q1 — Repairs Bridge 6, Loop 4
T3 Amygdala Tagger — Q4 — Repairs Bridge 5, Loop 3
T4 Neocortex Warehouse — Q2+Q3 — Repairs Stage 4 Storage
T5 Striatum Casino — Q2 — Repairs Loop 1, Bridge 4
"""

from dataclasses import dataclass
from typing import List, Dict

@dataclass
class TechTier:
    tier_id: str
    name: str
    repairs: str
    adapter: str
    unlock_quest: str
    levels: List[str]
    effect_pfc: float = 0.0
    effect_cortisol: float = 0.0
    effect_adapter_quality: float = 0.0

TECH_TREE: Dict[str, TechTier] = {
    "T1": TechTier(
        tier_id="T1", name="Hippocampus Index",
        repairs="Stage 4, Bridge 2 Consolidation",
        adapter="hippocampus-to-neocortex",
        unlock_quest="Q3",
        levels=["Sleep Train", "Replay Theater", "Pattern Separation Lab", "Engram Archive"],
        effect_adapter_quality=0.05,
    ),
    "T2": TechTier(
        tier_id="T2", name="Prefrontal Inspector",
        repairs="Bridge 6, Loop 4 Source",
        adapter="pfc-to-source-tag",
        unlock_quest="Q1",
        levels=["Source Checkpoint", "Reality Lab", "Metacognition Tower", "Wise Mayor"],
        effect_pfc=10.0,
    ),
    "T3": TechTier(
        tier_id="T3", name="Amygdala Tagger",
        repairs="Bridge 5, Loop 3 Emotion",
        adapter="event-to-tag",
        unlock_quest="Q4",
        levels=["Emotion Tagger", "Trauma Shield", "Resilience Grid", "Calm Power"],
        effect_cortisol=-10.0,
    ),
    "T4": TechTier(
        tier_id="T4", name="Neocortex Warehouse",
        repairs="Stage 4 Storage",
        adapter="schema-to-chem",
        unlock_quest="Q2+Q3",
        levels=["Method of Loci Palace", "Schema Library", "Bilingual District", "Life Story Landmark"],
        effect_adapter_quality=0.05,
    ),
    "T5": TechTier(
        tier_id="T5", name="Striatum Casino",
        repairs="Loop 1, Bridge 4 Dopamine",
        adapter="error-to-dopamine",
        unlock_quest="Q2",
        levels=["Prediction Error Detector", "Habit Highway", "Motivation Engine", "Flow State"],
        effect_adapter_quality=0.05,
    ),
}

def get_tech(tier_id: str) -> TechTier:
    return TECH_TREE[tier_id]

def show_tree(unlocked: List[str] = None):
    unlocked = unlocked or []
    print("\n=== TECH TREE ===")
    for tid, tier in TECH_TREE.items():
        status = "★ UNLOCKED" if tid in unlocked else "○ Locked"
        print(f"  {tid} {tier.name} — {status}")
        print(f"    Repairs: {tier.repairs} | Adapter: {tier.adapter} | Unlock: {tier.unlock_quest} Win")
        print(f"    Levels: {' → '.join(tier.levels)}")
        if tid in unlocked:
            print(f"    Effect: PFC +{tier.effect_pfc}, Cortisol {tier.effect_cortisol}, Adapter Quality +{tier.effect_adapter_quality}")

if __name__ == "__main__":
    show_tree(unlocked=["T1", "T2"])