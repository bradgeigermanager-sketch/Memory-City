"""
conceptual/narrative.py — S2B Narrative Structures
Repo: BeliefSim (Schema = Adapter)
Adapter: schema-to-chem (From), chem-to-schema (To)
"""

from dataclasses import dataclass, field
from typing import List

@dataclass
class Schema:
    """
    Schema = Adapter. It translates Chemical pattern -> Conceptual story.
    If adapter is wrong, story is wrong — even if chemical pattern is strong.
    """
    name: str  # e.g., "Restaurant", "I am sensitive", "Birthday Party"
    expected_details: List[str] = field(default_factory=list)
    quality: float = 0.70  # Translation correctness
    strength: float = 0.70  # Translation influence

    def fill_gaps(self, fragments: List[str]) -> List[str]:
        """
        Schema fills gaps. If schema is wrong, it invents script-consistent details.
        This is S6 Glitch 1 + Q1 Lose: Schema invents "crying" because it fits "sensitive".
        """
        filled = list(fragments)
        for expected in self.expected_details:
            if expected not in filled:
                # Schema invents detail that fits schema — feels true, may be false
                filled.append(f"{expected} [SCHEMA-FILLED — may be false]")
        return filled

    def coherence(self, fragments: List[str]) -> float:
        """How well do fragments fit schema? High coherence feels true."""
        if not self.expected_details:
            return 0.6
        matches = sum(1 for e in self.expected_details if any(e.lower() in f.lower() for f in fragments))
        return matches / len(self.expected_details)

@dataclass
class NarrativeIdentity:
    """S2B: Life story from Self-Defining Memories."""
    self_defining: List[str] = field(default_factory=list)
    schema: Schema = None

    def __post_init__(self):
        if self.schema is None:
            self.schema = Schema(name="Neutral", expected_details=[])

    def add_self_defining(self, fact: str, is_false: bool = False):
        self.self_defining.append(fact)
        if is_false:
            # False self-defining becomes identity — filters all future encoding
            # Q1 Lose: "I cried" -> "I am sensitive" -> Schema changes
            self.schema = Schema(
                name=f"False: {fact}",
                expected_details=[fact, "sensitive", "emotional"],
                quality=0.40,
                strength=0.85,  # Low Quality + High Strength = Dangerous
            )
        return self

    def coherence(self) -> float:
        """How coherent is life story? High coherence feels true."""
        if not self.self_defining:
            return 0.6
        return 0.6 + len(self.self_defining) * 0.02

def apply_schema(fragments: List[str], schema: Schema) -> List[str]:
    return schema.fill_gaps(fragments)