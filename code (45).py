"""
translation/translation_engine.py — S8 Translation Layer
System 8: Six Bridges as Translation + System 5 Loops as Adapter Weights

Core Idea:
  Chemical speaks ions, voltages, timing.
  Conceptual speaks words, stories, beliefs.
  They don't share a language. You need a Transformer to translate,
  and an Adapter per bridge so you don't retrain the whole brain.

  Base Model = Shared Brain (Frozen) — e.g., facebook/nllb-200-distilled-600M
  Adapter = Small plug-in (1-5% params) — LoRA / AdapterHub

  Why adapters, not full fine-tuning?
  Full fine-tuning = Rewiring whole brain for one task -> Catastrophic forgetting.
  Adapter = Small schema on top of shared system. Stack, swap, compose.
  That's how brain works: You don't retrain all synapses to learn a new language.
  You add a schema.

Adapter Principles:
  Quality (0-1) = Translation correctness
  Strength (0-1) = Translation influence (in PEFT: lora_alpha / r)
  Danger = Low Quality + High Strength = Delusion
  Health = High Quality + High Strength = Trusted
  Training: Correct training ↑ Quality. Incorrect training ↑ Strength, ↓ Quality.

Round-Trip Test:
  Translate Chemical -> Conceptual -> Chemical.
  If round-trip preserves meaning, Fidelity high, False Memory Risk low.
  Fidelity = Quality(To) * Quality(From). False Memory Risk = 1 - Fidelity.
"""

from dataclasses import dataclass, field
from typing import Dict, List
import sys
sys.path.append("src/core")
from types import Adapter

# ──────────────────────────────────────────────
# Adapter Registry — All Adapters To + From Each
# ──────────────────────────────────────────────

class AdapterRegistry:
    """
    Registry for all adapters: Bridge adapters + Quest adapters + System adapters.
    One adapter per bridge per direction (To + From) = 12 bridge adapters.
    Plus quest adapters (Q1-Q8) = 8+ adapters.
    """

    def __init__(self):
        self.adapters: Dict[str, Adapter] = {}
        self._register_bridges()
        self._register_systems()
        self._register_quests()

    def _register_bridges(self):
        """6 Bridges x 2 Directions = 12 Bridge Adapters"""
        bridges = [
            "bridge1_encoding",
            "bridge2_consolidation",
            "bridge3_retrieval",
            "bridge4_dopamine",
            "bridge5_cortisol",
            "bridge6_source",
        ]
        for bridge in bridges:
            # To: Chemical -> Conceptual
            self.adapters[f"{bridge}-to"] = Adapter(
                name=f"{bridge}-to",
                bridge=bridge,
                direction="to",
                quality=0.70,
                strength=0.70,
            )
            # From: Conceptual -> Chemical
            self.adapters[f"{bridge}-from"] = Adapter(
                name=f"{bridge}-from",
                bridge=bridge,
                direction="from",
                quality=0.70,
                strength=0.70,
            )

    def _register_systems(self):
        """System adapters: S1 Chemical, S2 Conceptual, Stages, Loops"""
        system_adapters = {
            # S1 Chemical
            "chem-to-concept": ("S1 Chemical", "to", 0.70, 0.70),
            "concept-to-chem": ("S1 Chemical", "from", 0.70, 0.70),
            # S2 Conceptual
            "chem-to-schema": ("S2 Conceptual", "to", 0.70, 0.70),
            "schema-to-chem": ("S2 Conceptual", "from", 0.70, 0.70),
            "chem-to-narrative": ("S2 Conceptual", "to", 0.70, 0.70),
            # Stages
            "sensory-to-attention": ("Stage 1", "to", 0.75, 0.70),
            "workbench-to-episode": ("Stage 2", "to", 0.70, 0.70),
            "firing-to-strength": ("Stage 3", "to", 0.80, 0.70),
            "hippocampus-to-neocortex": ("Stage 4", "to", 0.70, 0.70),
            "cue-to-memory": ("Stage 5", "to", 0.70, 0.75),
            "memory-to-cue": ("Stage 5", "from", 0.70, 0.70),
            # Loops
            "error-to-dopamine": ("Loop 1", "to", 0.80, 0.70),
            "threat-to-cortisol": ("Loop 2", "from", 0.85, 0.80),
            "event-to-tag": ("Loop 3", "to", 0.80, 0.70),
            "pfc-to-source-tag": ("Loop 4", "to", 0.75, 0.70),
            "source-tag-to-belief": ("Loop 4", "from", 0.70, 0.70),
            # Bridge-specific (detailed)
            "glutamate-to-meaning": ("Bridge 1", "to", 0.75, 0.70),
            "protein-to-permanence": ("Bridge 2", "to", 0.70, 0.70),
            "reactivation-to-re-experiencing": ("Bridge 3", "to", 0.70, 0.70),
            "error-to-motivation": ("Bridge 4", "to", 0.80, 0.70),
            "cortisol-to-threat-meaning": ("Bridge 5", "to", 0.85, 0.80),
        }
        for name, (bridge, direction, quality, strength) in system_adapters.items():
            self.adapters[name] = Adapter(
                name=name,
                bridge=bridge,
                direction=direction,
                quality=quality,
                strength=strength,
            )

    def _register_quests(self):
        """Quest adapters: Q1-Q8 — Each quest has a specific adapter pair"""
        quest_adapters = {
            # Q1 Birthday: Photo (High Q, Low S) vs Suggestion (Low Q, High S)
            "q1_photo-to-memory": ("Q1 Birthday", "to", 0.80, 0.60),
            "q1_suggestion-to-imagination": ("Q1 Birthday", "from", 0.40, 0.85),
            # Q2 Keys: Intention to Cue
            "q2_cue-to-action": ("Q2 Keys", "to", 0.75, 0.70),
            "q2_intention-to-cue": ("Q2 Keys", "from", 0.70, 0.70),
            # Q3 Exam: Fact to Retention
            "q3_fact-to-retention": ("Q3 Exam", "to", 0.75, 0.70),
            # Q4 Trauma: Fear (High Q, High S) vs Safety (Low Q, Low S -> trained)
            "q4_trigger-to-fear": ("Q4 Trauma", "to", 0.90, 0.95),
            "q4_trigger-to-safety": ("Q4 Trauma", "to", 0.20, 0.30),
            "q4_safety-to-calm": ("Q4 Trauma", "from", 0.20, 0.30),
            # Q5 Collective: Symbol to Memory
            "q5_symbol-to-memory": ("Q5 Collective", "to", 0.60, 0.80),
            "q5_memory-to-symbol": ("Q5 Collective", "from", 0.70, 0.70),
            # Q6 Aging: Similar to Distinct (Pattern Separation)
            "q6_similar-to-distinct": ("Q6 Aging", "to", 0.70, 0.70),
            "q6_gist-to-detail": ("Q6 Aging", "from", 0.60, 0.75),
            # Q7 Child: Leading to Imagination
            "q7_question-to-memory": ("Q7 Child", "to", 0.75, 0.70),
            "q7_leading-to-imagination": ("Q7 Child", "from", 0.40, 0.85),
            # Q8 Deepfake: AI Image to Memory
            "q8_ai-image-to-memory": ("Q8 Deepfake", "to", 0.50, 0.85),
            "q8_memory-to-ai-image": ("Q8 Deepfake", "from", 0.70, 0.70),
        }
        for name, (bridge, direction, quality, strength) in quest_adapters.items():
            self.adapters[name] = Adapter(
                name=name,
                bridge=bridge,
                direction=direction,
                quality=quality,
                strength=strength,
            )

    def get(self, name: str) -> Adapter:
        if name not in self.adapters:
            raise KeyError(f"Adapter '{name}' not found. Available: {list(self.adapters.keys())[:10]}...")
        return self.adapters[name]

    def list_all(self) -> List[str]:
        return list(self.adapters.keys())

    def list_by_bridge(self, bridge: str) -> List[str]:
        return [name for name, adapter in self.adapters.items() if adapter.bridge == bridge]

    def dangerous_adapters(self) -> List[Adapter]:
        """Low Quality + High Strength = Delusion"""
        return [a for a in self.adapters.values() if a.is_dangerous]

    def trusted_adapters(self) -> List[Adapter]:
        return [a for a in self.adapters.values() if a.is_trusted]

# ──────────────────────────────────────────────
# Translation Engine — Uses Registry
# ──────────────────────────────────────────────

class TranslationEngine:
    """
    Translation Engine: Registry + Translate + Round-Trip
    This is the S8 engine that all quests use for translation.
    """

    def __init__(self):
        self.registry = AdapterRegistry()
        self.adapters = self.registry.adapters  # Alias for compatibility

    def get(self, name: str) -> Adapter:
        return self.registry.get(name)

    def translate(self, text: str, adapter_name: str, pfc: float = 80.0) -> tuple[str, float]:
        """
        Translate via one adapter.
        MOCK in v3.1 — Real HF translation is in train_adapter.py / hf_translation.py
        This mock models the QUALITY of translation, not the text itself.
        For real translation, use HF model.generate().
        """
        adapter = self.get(adapter_name)
        return adapter.translate(text, pfc=pfc)

    def round_trip(self, text: str, bridge: str, pfc: float = 80.0) -> dict:
        """
        Round-Trip Fidelity Test: To + From should preserve meaning.
        If not, false memory risk.
        Fidelity = Quality(To) * Quality(From)
        False Memory Risk = 1 - Fidelity
        """
        to_adapter = self.get(f"{bridge}-to")
        from_adapter = self.get(f"{bridge}-from")
        to_text, to_conf = to_adapter.translate(text, pfc=pfc)
        from_text, from_conf = from_adapter.translate(to_text, pfc=pfc)
        fidelity = to_conf * from_conf
        return {
            "to": (to_text, to_conf),
            "from": (from_text, from_conf),
            "fidelity": fidelity,
            "false_memory_risk": 1.0 - fidelity,
            "interpretation": "High fidelity = Translation preserves meaning, Low false memory risk" if fidelity > 0.60 else "Low fidelity = Translation error, High false memory risk",
        }

    def check_all_bridges(self, pfc: float = 80.0) -> dict:
        """Check round-trip fidelity for all 6 bridges."""
        results = {}
        for bridge in ["bridge1_encoding", "bridge2_consolidation", "bridge3_retrieval",
                       "bridge4_dopamine", "bridge5_cortisol", "bridge6_source"]:
            results[bridge] = self.round_trip("Test memory", bridge, pfc=pfc)
        return results

    def train_adapter(self, adapter_name: str, correct: bool, sleep: bool = False, therapy: bool = False) -> Adapter:
        """Train one adapter (EMDR / Testing / Suggestion)."""
        adapter = self.get(adapter_name)
        adapter.train(correct=correct, sleep=sleep, therapy=therapy)
        return adapter

    def interfere(self, target_name: str, source_name: str, strength: float = 0.5):
        """Suggestion interferes: Source adapter degrades Target adapter."""
        target = self.get(target_name)
        source = self.get(source_name)
        target.interfere(source, strength=strength)
        return target

# Alias for compatibility with earlier versions
TranslationEngineV2 = TranslationEngine

# --- Test ---
if __name__ == "__main__":
    print("=== Translation Engine ===")
    engine = TranslationEngine()
    print(f"Total adapters: {len(engine.registry.list_all())}")
    print(f"Bridges: {engine.registry.list_by_bridge('bridge6_source')}")
    print(f"Dangerous adapters: {[a.name for a in engine.registry.dangerous_adapters()]}")
    print(f"  -> Suggestion (Low Q, High S) and Fear (High Q, High S) are dangerous in different ways")
    print(f"Trusted adapters: {[a.name for a in engine.registry.trusted_adapters()]}")

    print("\n=== Translate via Bridge 6 ===")
    text, conf = engine.translate("I was smiling", adapter_name="bridge6_source-to", pfc=80)
    print(f"  {text}")

    print("\n=== Round-Trip: Bridge 6, PFC High (85) ===")
    rt = engine.round_trip("I was smiling", "bridge6_source", pfc=85)
    print(f"  Fidelity={rt['fidelity']:.2f}, False Memory Risk={rt['false_memory_risk']:.2f}")
    print(f"  {rt['interpretation']}")

    print("\n=== Round-Trip: Bridge 6, PFC Low (40) ===")
    rt2 = engine.round_trip("I was smiling", "bridge6_source", pfc=40)
    print(f"  Fidelity={rt2['fidelity']:.2f}, False Memory Risk={rt2['false_memory_risk']:.2f}")
    print(f"  {rt2['interpretation']}")

    print("\n=== Q1: Suggestion vs Photo ===")
    photo = engine.get("q1_photo-to-memory")
    suggestion = engine.get("q1_suggestion-to-imagination")
    print(f"  Photo: Q={photo.quality:.2f}, S={photo.strength:.2f} (High Q, Low S)")
    print(f"  Suggestion: Q={suggestion.quality:.2f}, S={suggestion.strength:.2f} (Low Q, High S)")
    print(f"  -> Suggestion wins on Strength, even though Photo wins on Quality. That is the danger.")

    print("\n=== Q4: Fear vs Safety ===")
    fear = engine.get("q4_trigger-to-fear")
    safety = engine.get("q4_trigger-to-safety")
    print(f"  Fear: Q={fear.quality:.2f}, S={fear.strength:.2f}")
    print(f"  Safety: Q={safety.quality:.2f}, S={safety.strength:.2f}")
    print(f"  -> Fear dominates. EMDR trains Safety: Q 0.20 -> 0.85")

    print("\n=== Train Safety Adapter (EMDR, 6 sessions) ===")
    for session in range(6):
        for trial in range(5):
            engine.train_adapter("q4_trigger-to-safety", correct=True, therapy=True)
        safety = engine.get("q4_trigger-to-safety")
        print(f"  Session {session+1}: Safety Q={safety.quality:.2f}")
    print(f"  Final: Safety Q={safety.quality:.2f} vs Fear Q={fear.quality:.2f} — Safety now competitive")