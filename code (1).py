"""
core/types.py — Core Types for Memory City
Every file imports from here. No duplicate definitions.

Maps to:
  S1 Chemical — Synapse, Modulators, Structures
  S2 Conceptual — Memory Types, Narrative, Metacognition
  S3 Stages — Engram is the unit that flows through all stages
  S8 Translation — Adapter is the translator
  S9 Repos — FSRS Card = Engram, MINERVA Trace = Engram view
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional
import math

# ──────────────────────────────────────────────
# Enums
# ──────────────────────────────────────────────

class SourceTag(Enum):
    """Where did this memory come from? — S2C, S4 Bridge 6"""
    PERCEIVED = "Perceived"  # Actually experienced
    IMAGINED = "Imagined"    # Imagined / Suggested
    DREAMED = "Dreamed"      # Dreamed
    TOLD = "Told"            # Told by someone else
    UNKNOWN = "???"          # Source lost — danger

class MemoryType(Enum):
    """S2A Memory Types"""
    EPISODIC = "Episodic"      # What+Where+When+Feeling
    SEMANTIC = "Semantic"      # Facts, no timestamp
    PROCEDURAL = "Procedural"  # Skills, habits
    PROSPECTIVE = "Prospective"  # For the future
    COLLECTIVE = "Collective"  # Shared stories

class Stage(Enum):
    """S3 Five Stages"""
    INTAKE = 1
    WORKBENCH = 2
    WELDING = 3
    TRANSFER = 4
    REASSEMBLY = 5

# ──────────────────────────────────────────────
# Engram — The Unit (S1A, S3, S9 FSRS Card)
# ──────────────────────────────────────────────

@dataclass
class Engram:
    """
    One memory trace.
    This IS the FSRS Card. This IS the MINERVA 2 Trace. This IS the Engram.
    One object, three views — that is the cohesion.

    Chemical view: stability, difficulty, protein
    Conceptual view: confidence, belief, source_tag, coherence
    Translation view: adapter_quality, adapter_strength
    """
    fact: str
    memory_type: MemoryType = MemoryType.EPISODIC

    # ── Chemical (S1) ──
    stability: float = 1.2  # Days until retention drops to 90% — = LTP Strength
    difficulty: float = 5.0  # 1-10 — = 10 - Dopamine/10
    retention: float = 1.0  # 0-1 — = Accuracy (FSRS Retention)
    protein: float = 30.0  # 0-100 — Currency for Late LTP
    ca2: float = 0.0  # Calcium influx

    # ── Conceptual (S2) ──
    confidence: float = 0.5  # 0-1 — Feeling of "I remember"
    belief: float = 0.5  # 0-1 — Do I endorse this?
    vividness: float = 0.3  # 0-1 — MINERVA 2 Echo Strength
    familiarity: float = 0.3  # 0-1 — Feeling of knowing
    coherence: float = 0.6  # 0-1 — Fits life story?
    emotional_charge: float = 0.2  # 0-1 — Amygdala tag
    source_tag: SourceTag = SourceTag.PERCEIVED
    is_false: bool = False  # True if schema-filled, not encoded

    # ── Translation (S8) ──
    adapter_quality: float = 0.70  # 0-1 — Translation correctness
    adapter_strength: float = 0.70  # 0-1 — Translation influence

    # ── Meta ──
    reviews: int = 0
    last_review_day: int = 0
    next_review_day: int = 1
    created_day: int = 0

    # ── Derived ──
    @property
    def accuracy(self) -> float:
        """Accuracy = Retention, unless false (then 0)."""
        return 0.0 if self.is_false else self.retention

    @property
    def alignment(self) -> float:
        """Win condition: 100 - |Confidence - Accuracy| * 100"""
        return 100 - abs(self.confidence * 100 - self.accuracy * 100)

    @property
    def echo_strength(self) -> float:
        """MINERVA 2 Echo = Vividness = f(Stability)"""
        return 1 - math.exp(-max(0.0, self.stability) / 10.0)

    def update_retention(self, current_day: int):
        """FSRS Retention: R = (1 + elapsed / (9 * Stability)) ^ -1"""
        elapsed = max(0, current_day - self.last_review_day)
        if self.stability <= 0:
            self.retention = 0.0
        else:
            self.retention = (1 + elapsed / (9 * self.stability)) ** -1
        # Sync vividness from stability (MINERVA 2 view)
        self.vividness = self.echo_strength
        # If false, familiarity stays high (rehearsed) but accuracy = 0
        if self.is_false:
            self.familiarity = self.vividness
        else:
            self.familiarity = self.retention * 0.9 + self.vividness * 0.1
        return self

    def update_adapter_from_fsrs(self):
        """FSRS -> Adapter: Stability -> Quality, Difficulty -> Strength"""
        self.adapter_quality = max(0.10, min(0.98, 1 - math.exp(-max(0.0, self.stability) / 10.0)))
        self.adapter_strength = max(0.10, min(0.98, 1.0 - (self.difficulty / 10.0) * 0.6))
        return self

# ──────────────────────────────────────────────
# Chemical State — Modulators + Structures (S1B + S1C)
# ──────────────────────────────────────────────

@dataclass
class ChemicalState:
    """Whole Chemical City state for one player."""
    ap: float = 100.0  # Attention Points
    glutamate: float = 80.0
    ca2: float = 0.0
    dopamine: float = 50.0  # 0-100
    cortisol: float = 20.0  # 0-100
    acetylcholine: float = 60.0  # High = Encode, Low = Replay
    norepinephrine: float = 50.0
    protein: float = 30.0
    bdnf: float = 50.0

    # Structures (S1C)
    hippocampus: float = 70.0  # 0-100 — Index capacity
    neocortex: float = 70.0  # Warehouse capacity
    pfc: float = 80.0  # Inspector strength — 0-100
    striatum: float = 50.0  # Habit strength
    amygdala: float = 50.0  # Emotional tagging

    def prediction_error(self, expected: float, actual: float) -> float:
        """Loop 1: Reward Prediction Error = Actual - Expected"""
        return actual - expected

    def dopamine_from_error(self, error: float):
        """Loop 1: Positive error -> DA burst, Negative -> dip, Zero -> no change"""
        if error > 0:
            self.dopamine = min(100, self.dopamine + error * 0.5)
        elif error < 0:
            self.dopamine = max(0, self.dopamine + error * 0.5)
        return self.dopamine

    def cortisol_tax(self) -> float:
        """
        Loop 2: Cortisol tax on Hippocampus + PFC.
        Returns multiplier for Hippocampus/PFC effectiveness.
        Cortisol 20 -> 0.9, Cortisol 90 -> 0.3
        """
        return max(0.1, 1.0 - (self.cortisol / 100.0) * 0.8)

    def pfc_effective(self) -> float:
        """PFC after Cortisol tax — this is the Inspector that actually runs."""
        return self.pfc * self.cortisol_tax()

    def source_score(self, source_lost: bool = False) -> float:
        """
        Bridge 6: Source Score = PFC - Cortisol/2 - 20 if Tag Lost
        Used in Q1, Q4, Q7.
        """
        score = self.pfc_effective() - (self.cortisol / 2)
        if source_lost:
            score -= 20
        return score

# ──────────────────────────────────────────────
# Conceptual State — Narrative + Metacognition (S2)
# ──────────────────────────────────────────────

@dataclass
class ConceptualState:
    """Whole Conceptual City state for one player."""
    narrative_identity: str = "I am a person who remembers well"
    schema: str = "Neutral"
    coherence: float = 0.60
    belief: float = 0.50
    confidence: float = 0.50

    # Self-defining memories (S2B) — list of facts that define identity
    self_defining: List[str] = field(default_factory=list)

    def update_schema(self, new_schema: str):
        self.schema = new_schema
        return self

    def add_self_defining(self, fact: str, is_false: bool = False):
        """
        S2B: False self-defining memories become identity.
        Q1 Lose: False "I cried" becomes "I am sensitive" -> filters all future encoding.
        """
        self.self_defining.append(fact)
        if is_false:
            # False identity changes schema
            self.schema = f"False: {fact}"
            self.coherence = max(0.1, self.coherence - 0.1)
        return self

# ──────────────────────────────────────────────
# Adapter — Translation Unit (S8)
# ──────────────────────────────────────────────

@dataclass
class Adapter:
    """
    One adapter = one translation direction for one bridge/quest/system.
    In HF terms: LoRA weights on frozen base.
    In Memory City terms: A schema that translates Chemical <-> Conceptual.
    """
    name: str  # e.g., "bridge6_source-to", "q1_suggestion-to-imagination"
    bridge: str = ""
    direction: str = "to"  # "to" = Chemical->Conceptual, "from" = Conceptual->Chemical
    quality: float = 0.70  # Translation correctness — 0-1
    strength: float = 0.70  # Translation influence — 0-1
    history: List[tuple] = field(default_factory=list)

    @property
    def is_dangerous(self) -> bool:
        """Low Quality + High Strength = Delusion. S8 core rule."""
        return self.quality < 0.50 and self.strength > 0.75

    @property
    def is_trusted(self) -> bool:
        return self.quality > 0.80 and self.strength > 0.70

    def translate(self, text: str, pfc: float = 80.0) -> tuple[str, float]:
        """Translate via this adapter. PFC controls confidence."""
        pfc_factor = max(0.1, min(1.0, pfc / 80.0))
        confidence = self.quality * pfc_factor * self.strength
        if self.direction == "to":
            translated = f"[Conceptual] {text} -> via {self.name} (conf={confidence:.2f})"
        else:
            translated = f"[Chemical] {text} -> via {self.name} (conf={confidence:.2f})"
        return translated, confidence

    def train(self, correct: bool, sleep: bool = False, therapy: bool = False):
        """
        Train adapter: EMDR / Testing / Spacing / Suggestion.
        Correct: Quality ↑. Incorrect: Quality ↓, Strength ↑ (false strengthens).
        """
        if correct:
            gain = 0.05
            if therapy:
                gain = 0.12  # EMDR: Safe reactivation, faster retraining
            if sleep:
                gain *= 1.5  # Sleep consolidates
            self.quality = min(0.98, self.quality + gain)
            self.history.append((True, sleep, therapy))
        else:
            self.quality = max(0.10, self.quality - 0.03)
            self.strength = min(0.98, self.strength + 0.05)
            self.history.append((False, sleep, therapy))
        return self

    def interfere(self, other: "Adapter", strength: float = 0.5):
        """Suggestion interferes: Other adapter degrades this one."""
        self.quality = max(0.10, self.quality - other.strength * strength * 0.2)
        self.strength = min(0.98, self.strength + strength * 0.1)
        return self

    def fidelity(self, pfc: float = 80.0) -> float:
        return self.quality * max(0.1, pfc / 80.0)

# ──────────────────────────────────────────────
# Player — One Person, Two Cities
# ──────────────────────────────────────────────

@dataclass
class Player:
    """One player: Chemical + Conceptual + Engrams + Adapters."""
    name: str
    chemical: ChemicalState = field(default_factory=ChemicalState)
    conceptual: ConceptualState = field(default_factory=ConceptualState)
    engrams: List[Engram] = field(default_factory=list)
    adapters: dict = field(default_factory=dict)
    day: int = 0

    def add_engram(self, engram: Engram) -> Engram:
        self.engrams.append(engram)
        return engram

    def get_engram(self, fact: str) -> Optional[Engram]:
        for e in self.engrams:
            if e.fact == fact:
                return e
        return None

    def alignment_avg(self) -> float:
        if not self.engrams:
            return 100.0
        return sum(e.alignment for e in self.engrams) / len(self.engrams)

    def retention_avg(self) -> float:
        if not self.engrams:
            return 0.0
        return sum(e.accuracy for e in self.engrams) / len(self.engrams)