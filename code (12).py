"""
stages/stage2_workbench.py — S3 Stage 2: Workbench — Working Memory
Repo: CogMem (Baddeley) + Feedback EVC (Visual Cortex)
Bridge: Bridge 1 Encoding (part 2)
Adapter: workbench-to-episode (To), episode-to-workbench (From)
"""

from dataclasses import dataclass, field
from typing import List
import sys
sys.path.append("src/core")
from types import ChemicalState, Engram

@dataclass
class Workbench:
    """
    Baddeley Workbench: 4 lanes, ~4 chunks.
    Central Executive, Phonological Loop, Visuo-Spatial Sketchpad, Episodic Buffer.
    """
    capacity_chunks: int = 4
    items: List[str] = field(default_factory=list)
    pfc: float = 80.0
    cortisol: float = 20.0

    @property
    def load(self) -> int:
        return len(self.items)

    @property
    def is_overloaded(self) -> bool:
        return self.load > self.capacity_chunks

    def add(self, item: str) -> dict:
        """Add item to Workbench. If overloaded, Binding Error."""
        self.items.append(item)
        if self.is_overloaded:
            return {
                "added": True,
                "overloaded": True,
                "glitch": "Binding Error — Foreman overloaded, features miscombined",
                "items": self.items.copy(),
            }
        return {"added": True, "overloaded": False, "items": self.items.copy()}

    def chunk(self, items: List[str], schema: str = "") -> dict:
        """
        Chunking via Schema: 4 items -> 1 chunk if schema packs them.
        Example: ["C","A","T"] -> ["CAT"] if schema = "Animal"
        This is how schemas free Workbench space.
        """
        if not schema:
            return {"chunks": items, "chunks_count": len(items), "freed": 0}
        # Schema packs items into 1 chunk
        chunked = [f"[{schema}: {'+'.join(items)}]"]
        freed = len(items) - 1
        return {"chunks": chunked, "chunks_count": 1, "freed": freed}

    def binding_error(self) -> dict:
        """
        Binding Error: Face + Name swapped.
        Stage 2 failure appears as Stage 5 error.
        """
        if len(self.items) >= 2:
            # Swap first two items (simulated binding error)
            swapped = [self.items[1], self.items[0]] + self.items[2:]
            return {
                "error": True,
                "original": self.items.copy(),
                "swapped": swapped,
                "description": "Binding Error: Face A + Name B swapped -> False Memory at Stage 5",
            }
        return {"error": False}

    def phonological_similarity(self, word1: str, word2: str) -> bool:
        """Phonological Similarity Effect: Similar-sounding words confuse Loop."""
        # Simplified: If first 2 letters same, similar
        return word1[:2].lower() == word2[:2].lower()

@dataclass
class Stage2Workbench:
    chemical: ChemicalState = None
    workbench: Workbench = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()
        if self.workbench is None:
            self.workbench = Workbench(pfc=self.chemical.pfc, cortisol=self.chemical.cortisol)

    def hold(self, items: List[str], schema: str = "") -> dict:
        """Hold items in Workbench. Chunk if schema available."""
        if schema:
            chunked = self.workbench.chunk(items, schema)
            self.workbench.items = chunked["chunks"]
            return {
                "chunks": chunked["chunks"],
                "load": len(chunked["chunks"]),
                "overloaded": False,
                "method": f"Chunked via schema '{schema}' — Freed {chunked['freed']} slots",
            }
        else:
            for item in items:
                result = self.workbench.add(item)
                if result["overloaded"]:
                    return result
            return {"chunks": self.workbench.items.copy(), "load": self.workbench.load, "overloaded": False}

def intake_to_workbench(items: List[str], schema: str = "", pfc: float = 80.0) -> dict:
    stage = Stage2Workbench()
    stage.workbench.pfc = pfc
    return stage.hold(items, schema)

# --- Test ---
if __name__ == "__main__":
    wb = Workbench()
    print("=== Workbench: Overload ===")
    for item in ["Phone", "Keys", "Coffee", "Bag", "Coat"]:
        r = wb.add(item)
        print(f"  Add {item}: Load={len(r['items'])}, Overloaded={r['overloaded']}")
    print("\n=== Workbench: Chunking ===")
    wb2 = Workbench()
    chunked = wb2.chunk(["C", "A", "T", "D", "O", "G"], schema="Animals")
    print(f"  Chunked: {chunked['chunks']}, Freed={chunked['freed']}")
    print("\n=== Workbench: Binding Error ===")
    wb3 = Workbench(items=["Face A", "Name B"])
    print(f"  Binding Error: {wb3.binding_error()}")