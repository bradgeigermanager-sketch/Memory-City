"""
conceptual/memory_types.py — S2A Memory Types
Repo: CogMem (Episodic/Semantic), BeliefSim (Autobiographical)
"""

from dataclasses import dataclass
from enum import Enum

class MemoryTypeClassifier:
    """Classify experience into memory type — S2A flowchart."""

    @staticmethod
    def classify(can_state: bool, is_skill: bool, is_future: bool, has_timestamp: bool) -> str:
        if is_future:
            return "Prospective"  # Q2
        if is_skill:
            return "Procedural"  # Striatum
        if can_state:
            if has_timestamp:
                return "Episodic"  # Hippocampus
            else:
                return "Semantic"  # Neocortex
        return "Unknown"

def classify(can_state: bool, is_skill: bool, is_future: bool, has_timestamp: bool) -> str:
    return MemoryTypeClassifier.classify(can_state, is_skill, is_future, has_timestamp)