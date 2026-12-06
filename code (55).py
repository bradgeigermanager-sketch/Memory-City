"""
integration/fsrs_to_translation.py — S3 Stage 4 (FSRS) -> S8 Translation (Adapters)
Game Proxy: Adapter Quality is proxy for FSRS Stability, not real HF BLEU.
Real HF Quality = BLEU / COMET on validation set. See translation/train_adapter.py.
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Adapter
import math

@dataclass
class FSRSState:
    stability: float
    retention: float
    difficulty: float

def fsrs_to_adapter(fsrs: FSRSState, adapter_name: str = "hippocampus-to-neocortex") -> Adapter:
    """FSRS Stability -> Adapter Quality, Difficulty -> Strength"""
    quality = 1 - math.exp(-max(0, fsrs.stability) / 10.0)
    quality = max(0.10, min(0.98, quality))
    strength = max(0.10, min(0.98, 1.0 - (fsrs.difficulty / 10.0) * 0.6))
    return Adapter(name=adapter_name, quality=quality, strength=strength)

def adapter_to_fsrs(adapter: Adapter) -> FSRSState:
    """Reverse: Adapter Quality -> FSRS Stability"""
    stability = -10 * math.log(max(0.02, 1 - adapter.quality))
    retention = adapter.quality * adapter.strength
    difficulty = max(1.0, min(10.0, (1.0 - adapter.strength) * 10.0 + 2.0))
    return FSRSState(stability=stability, retention=retention, difficulty=difficulty)

if __name__ == "__main__":
    print("=== FSRS -> Adapter ===")
    maya = FSRSState(stability=32.0, retention=0.935, difficulty=5.0)
    leo = FSRSState(stability=4.0, retention=0.554, difficulty=7.5)
    for fsrs, name in [(maya, "Maya"), (leo, "Leo")]:
        adapter = fsrs_to_adapter(fsrs)
        print(f"  {name}: Stability={fsrs.stability:.1f} -> Adapter Quality={adapter.quality:.2f}, Strength={adapter.strength:.2f}")