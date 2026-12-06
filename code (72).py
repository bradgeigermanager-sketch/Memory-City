"""
engine/game.py — Main Game Loop
Maps to: S15 Win Condition, S11 Quests, S12 Tech Tree
Uses: UnifiedMemoryEngine (Part 6), TranslationEngine (Part 5), Tech Tree (Part 8)
"""

from dataclasses import dataclass, field
from typing import List, Dict
import sys
sys.path.append("src/core")
sys.path.append("src/integration")
sys.path.append("src/translation")
from unified_engine import UnifiedMemoryEngine
from translation_engine import TranslationEngine

@dataclass
class Player:
    """Player state across all quests."""
    name: str = "Player"
    unlocked_tech: List[str] = field(default_factory=list)
    adapter_quality_boost: float = 0.0
    pfc_base: float = 80.0
    cortisol_base: float = 20.0
    quest_results: Dict[str, str] = field(default_factory=dict)
    total_alignment: float = 0.0

    def unlock(self, tech: str):
        if tech not in self.unlocked_tech:
            self.unlocked_tech.append(tech)
            print(f"  ★ UNLOCKED: {tech}")
            if tech == "T2 Prefrontal Inspector":
                self.pfc_base = min(95, self.pfc_base + 10)
            if tech == "T3 Amygdala Tagger":
                self.cortisol_base = max(10, self.cortisol_base - 10)
            if tech in ["T1 Hippocampus Index", "T5 Striatum Casino", "T4 Neocortex Warehouse"]:
                self.adapter_quality_boost += 0.05

class Game:
    """Main game: runs quests in order, tracks tech, shows dashboard."""

    def __init__(self, player_name: str = "Maya"):
        self.player = Player(name=player_name)
        self.translation_engine = TranslationEngine()
        self.current_quest = None

    def create_engine(self, fact: str, pfc: float = None, cortisol: float = None) -> UnifiedMemoryEngine:
        """Create engine with player bonuses (Tech Tree affects stats)."""
        pfc = pfc if pfc is not None else self.player.pfc_base
        cortisol = cortisol if cortisol is not None else self.player.cortisol_base
        engine = UnifiedMemoryEngine(fact=fact, pfc=pfc, cortisol=cortisol)
        engine.engram.adapter_quality = min(0.98, engine.engram.adapter_quality + self.player.adapter_quality_boost)
        return engine

    def record_result(self, quest_id: str, result: str, unlocks: List[str] = None):
        # Normalize: True -> "WIN", False -> "LOSE", "DRAW" -> "DRAW"
        if result is True:
            result = "WIN"
        elif result is False:
            result = "LOSE"
        self.player.quest_results[quest_id] = result
        print(f"\n=== {quest_id} RESULT: {result} ===")
        if result == "WIN" and unlocks:
            for tech in unlocks:
                self.player.unlock(tech)
        elif result == "DRAW":
            print("  → Partial unlock: Adapter quality +0.02")
            self.player.adapter_quality_boost += 0.02

    def show_player(self):
        print(f"\n=== PLAYER: {self.player.name} ===")
        print(f"  PFC Base: {self.player.pfc_base:.1f} | Cortisol Base: {self.player.cortisol_base:.1f}")
        print(f"  Adapter Boost: +{self.player.adapter_quality_boost:.2f}")
        print(f"  Unlocked Tech: {', '.join(self.player.unlocked_tech) if self.player.unlocked_tech else 'None'}")
        print(f"  Quests: {self.player.quest_results}")

    def check_win(self) -> bool:
        """Win Condition: All quests attempted, At least 3 WINs"""
        if len(self.player.quest_results) < 4:
            return False
        wins = sum(1 for r in self.player.quest_results.values() if r == "WIN")
        return wins >= 3

if __name__ == "__main__":
    game = Game("TestPlayer")
    game.show_player()
    game.record_result("Q1", "WIN", ["T2 Prefrontal Inspector"])
    game.record_result("Q2", "WIN", ["T5 Striatum Casino"])
    game.show_player()
    print(f"Win? {game.check_win()} (Need 4 quests, 3 wins)")