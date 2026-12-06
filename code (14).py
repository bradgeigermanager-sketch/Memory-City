"""
stages/stage4_transfer.py — S3 Stage 4: Transfer — Consolidation
Repo: py-fsrs + fsrs-optimizer + fsrs-rs (FSRS is Stage 4)
Bridge: Bridge 2 Consolidation
Adapter: hippocampus-to-neocortex (To), neocortex-to-hippocampus (From)

Two modes:
  Mode 1: Game FSRS-lite (simplified, for teaching) — USE FOR GAME
  Mode 2: Real FSRS (calls py-fsrs) — USE FOR ACCURATE SIMULATION
  Do NOT mix. Game FSRS-lite is NOT Real FSRS.
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState
import math
import random

# ──────────────────────────────────────────────
# Game FSRS-lite (for game, teaching)
# ──────────────────────────────────────────────

@dataclass
class Stage4Transfer:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def encode(self, engram: Engram, is_deep: bool, dopamine: float, day: int) -> Engram:
        """Stage 3 -> Stage 4: Initial Stability from encoding depth."""
        if is_deep:
            engram.stability = 1.2
            engram.difficulty = 5.0
            engram.confidence = 0.55
        else:
            engram.stability = 0.6
            engram.difficulty = 7.5
            engram.confidence = 0.60
        engram.difficulty = max(1.0, min(10.0, 10 - (dopamine / 10)))
        engram.last_review_day = day
        engram.next_review_day = day + 1
        engram.update_retention(day)
        engram.update_adapter_from_fsrs()
        return engram

    def review(self, engram: Engram, success: bool, slept: bool, day: int) -> Engram:
        """
        Stage 5 -> Stage 4: Retrieval -> Reconsolidation -> Transfer
        GAME SIMPLIFICATION — NOT Real FSRS:
          Success + Sleep = Stability x2.5 (Late LTP)
          Success, No Sleep = Stability x1.2 (Early LTP only)
          Fail = Stability x0.5
        Real FSRS: Scheduler.review_card() computes Stability from 17 weights.
        """
        engram.reviews += 1
        engram.last_review_day = day
        if success:
            multiplier = 2.5 if slept else 1.2
            # Difficulty adjustment: Easier cards grow faster
            difficulty_factor = 1.0 + (10 - engram.difficulty) * 0.05
            engram.stability *= multiplier * difficulty_factor
            engram.confidence = min(0.95, engram.confidence + 0.08)
        else:
            engram.stability *= 0.5
            engram.confidence = max(0.10, engram.confidence - 0.15)
        # FSRS interval: Next review in ~ Stability days
        interval = max(1, int(engram.stability))
        engram.next_review_day = day + interval
        engram.update_retention(day)
        engram.update_adapter_from_fsrs()
        return engram

    def decay(self, engram: Engram, current_day: int) -> Engram:
        """Forgetting Curve: Retention decays if no review."""
        engram.update_retention(current_day)
        return engram

    def cram(self, engram: Engram, day: int, cortisol: float, pfc: float) -> Engram:
        """
        Massed encoding, no sleep, high cortisol.
        Stability jumps temporarily, but no Late LTP.
        Binding Error: PFC <50 + Cortisol >60 -> 20% False Memory.
        """
        engram.stability = 4.0
        engram.last_review_day = day
        engram.confidence = 0.90  # Fluency illusion
        engram.update_retention(day)
        if pfc < 50 and cortisol > 60:
            if random.random() < 0.20:
                engram.is_false = True
                engram.source_tag = None  # Source lost, will be set to UNKNOWN in core
                from types import SourceTag
                engram.source_tag = SourceTag.UNKNOWN
                engram.retention = 0.0
        engram.update_adapter_from_fsrs()
        return engram

    def sleep_transfer(self, engram: Engram, hours: float = 8.0) -> Engram:
        """
        Sleep: Systems Consolidation — Hippocampus Index -> Neocortex Warehouse
        Sleep does NOT check truth. It consolidates whatever was welded.
        """
        if hours >= 6:
            # Protein for Late LTP
            engram.protein = min(60, engram.protein + hours * 3.75)
            # Sleep consolidates: Stability slightly increases (Late LTP)
            engram.stability *= 1.1
        else:
            # Sleep deprivation: No transfer, Index overload
            engram.stability *= 0.9
        engram.update_adapter_from_fsrs()
        return engram

def transfer(engram: Engram, success: bool, slept: bool, day: int) -> Engram:
    stage = Stage4Transfer()
    return stage.review(engram, success, slept, day)

# ──────────────────────────────────────────────
# Real FSRS (for accurate simulation)
# ──────────────────────────────────────────────

try:
    from fsrs import Scheduler, Card, Rating
    HAS_PY_FSRS = True
except ImportError:
    HAS_PY_FSRS = False

class RealStage4Engine:
    """
    Real FSRS — calls py-fsrs Scheduler. Do NOT compute Stability yourself.
    Requires: pip install py-fsrs
    """

    def __init__(self):
        if not HAS_PY_FSRS:
            raise ImportError("pip install py-fsrs to use RealStage4Engine")
        self.scheduler = Scheduler()
        self.cards = {}  # fact -> Card

    def encode(self, fact: str):
        card = Card()
        self.cards[fact] = card
        return card

    def review(self, fact: str, rating: int):
        """
        rating: 1=Again, 2=Hard, 3=Good, 4=Easy
        Real FSRS computes new Stability/Difficulty from weights.
        """
        card = self.cards[fact]
        new_card, _log = self.scheduler.review_card(card, Rating(rating))
        self.cards[fact] = new_card
        return new_card

    def get_stability(self, fact: str) -> float:
        return self.cards[fact].stability

# --- Test ---
if __name__ == "__main__":
    from types import Engram
    stage = Stage4Transfer()
    e = Engram(fact="Hippocampus = Index, not Warehouse")
    e = stage.encode(e, is_deep=True, dopamine=60, day=0)
    print(f"Day 0: Stability={e.stability:.2f}, Retention={e.retention:.2f}, Adapter Q={e.adapter_quality:.2f}")
    # Maya path: 4 spaced reviews with sleep
    for day in [1, 3, 7, 10]:
        e = stage.review(e, success=True, slept=True, day=day)
        print(f"Day {day}: Stability={e.stability:.2f}, Retention={e.retention:.2f}, Next={e.next_review_day}, Adapter Q={e.adapter_quality:.2f}")
    e.update_retention(30)
    print(f"Day 30: Retention={e.retention:.2%} (Maya should be ~93%), Alignment={e.alignment:.1f}")
    # Cram test
    e2 = Engram(fact="Test")
    e2 = stage.cram(e2, day=10, cortisol=85, pfc=40)
    print(f"Cram: Stability={e2.stability:.1f}, Confidence={e2.confidence:.2f}, Is False={e2.is_false}")