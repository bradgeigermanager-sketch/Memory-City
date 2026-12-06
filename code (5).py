"""
chemical/structures.py — S1C Structures
Repo: CogMem (Hippocampus Index, PFC Inspector)
Stage: S3 Stage 4 Transfer, S3 Stage 5 Reassembly
"""

from dataclasses import dataclass
import random

@dataclass
class Hippocampus:
    """Index, not warehouse. Capacity ~70."""
    capacity: float = 70.0
    load: float = 0.0

    def add_pointer(self) -> bool:
        """Returns True if added, False if overload (overwrite)."""
        if self.load >= self.capacity:
            return False  # Overload -> Overwrite old
        self.load += 1
        return True

    def clear_via_sleep(self):
        """Sleep clears Index by transferring to Neocortex."""
        self.load = max(0, self.load * 0.2)

@dataclass
class DentateGyrus:
    """Pattern Separation: Keep similar distinct. Declines with age."""
    separation_quality: float = 0.85  # 1.0 = perfect, 0.3 = aging

    def separate(self, event_a: str, event_b: str) -> bool:
        """Returns True if kept distinct, False if merged (False Memory)."""
        # If separation quality low, similar events merge
        return random.random() < self.separation_quality

@dataclass
class CA3:
    """Pattern Completion: Partial cue -> Whole pattern."""

    def complete(self, cue: str, stored_patterns: list[str]) -> str | None:
        """Find best matching pattern for cue."""
        if not stored_patterns:
            return None
        # Simplified: If cue is substring of pattern, return pattern
        for pattern in stored_patterns:
            if cue.lower() in pattern.lower() or pattern.lower() in cue.lower():
                return pattern
        # If no exact match, return most similar (gist)
        return stored_patterns[0] if stored_patterns else None

@dataclass
class PrefrontalCortex:
    """Inspector: Checks Source. First to fail."""
    strength: float = 80.0
    cortisol: float = 20.0

    def effective_strength(self) -> float:
        """PFC after Cortisol tax."""
        tax = max(0.1, 1.0 - (self.cortisol / 100.0) * 0.8)
        return self.strength * tax

    def check_source(self, vividness: float, detail: float, coherence: float, plausibility: float) -> tuple[str, float]:
        """
        Bridge 6: Check 4 heuristics. Returns (source_tag, confidence).
        All 4 can be faked — Inspector is plausibility checker, not lie detector.
        """
        score = (vividness + detail + coherence + plausibility) / 4.0
        eff = self.effective_strength() / 100.0
        # If PFC high, score must be high to pass. If PFC low, rubber-stamp.
        threshold = 0.5 + (1 - eff) * 0.3  # Low PFC -> Lower threshold -> Rubber-stamp
        if score > threshold:
            return ("Perceived", score)
        else:
            return ("???", score)

@dataclass
class Structures:
    hippocampus: Hippocampus = None
    dentate: DentateGyrus = None
    ca3: CA3 = None
    pfc: PrefrontalCortex = None

    def __post_init__(self):
        if self.hippocampus is None:
            self.hippocampus = Hippocampus()
        if self.dentate is None:
            self.dentate = DentateGyrus()
        if self.ca3 is None:
            self.ca3 = CA3()
        if self.pfc is None:
            self.pfc = PrefrontalCortex()