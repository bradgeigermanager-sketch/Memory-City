"""
glitches/misinformation.py — S6 Glitch 2: Misinformation, Social, AI
Stage: S3 Stage 5 Reassembly (Reconsolidation Window)
Bridge: Bridge 3 Retrieval + Bridge 6 Source
Adapter: suggestion-to-imagination (From, Low Q 0.40, High S 0.85)
Repo: MINERVA 2 + Misinformation Multi-Agent + BeliefSim
Quests: Q1, Q5, Q8
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, SourceTag, Adapter

@dataclass
class Glitch2Misinformation:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def misinformation_effect(self, true_engram: Engram, misleading_info: str, pfc: float = 80.0) -> dict:
        """
        Misinformation Effect: Suggestion during reconsolidation window welds false detail.
        This is NOT lying. It's reconsolidation, not fabrication.
        """
        # Open reconsolidation window (retrieval makes trace labile)
        true_engram.is_false = False  # Initially true
        # Misleading info creates false trace
        false_engram = Engram(
            fact=f"{true_engram.fact} [FALSE: {misleading_info}]",
            stability=true_engram.stability * 0.8,
            retention=0.0,
            confidence=0.70,
            is_false=True,
            source_tag=SourceTag.UNKNOWN,
            vividness=0.70,
        )
        # Suggestion adapter: Low Quality, High Strength
        suggestion_adapter = Adapter(
            name="suggestion-to-imagination",
            bridge="bridge6_source",
            direction="from",
            quality=0.40,
            strength=0.85,
        )
        # Photo adapter: High Quality, Low Strength
        photo_adapter = Adapter(
            name="photo-to-memory",
            bridge="bridge6_source",
            direction="to",
            quality=0.80,
            strength=0.60,
        )
        # If PFC low, suggestion wins (strength beats quality)
        # If PFC high, photo wins (quality beats strength)
        if pfc < 60:
            winner = "Suggestion (False)"
            false_engram.confidence = 0.90
            outcome = "LOSE — Suggestion beats Photo, False becomes Belief"
        else:
            winner = "Photo (True)"
            false_engram.confidence = 0.40
            outcome = "WIN — Photo beats Suggestion, Corroboration works"
        return {
            "true_engram": true_engram.fact,
            "misleading_info": misleading_info,
            "false_engram": false_engram.fact,
            "suggestion_adapter": {"quality": suggestion_adapter.quality, "strength": suggestion_adapter.strength},
            "photo_adapter": {"quality": photo_adapter.quality, "strength": photo_adapter.strength},
            "winner": winner,
            "outcome": outcome,
            "mechanism": "Reconsolidation Window: Trace labile 2-6h, misleading info welds in as if original",
            "fix": "Corroboration + Source Question: 'Where did you see this? Photo? Told? Imagined?'",
        }

    def memory_conformity(self, person_a_belief: float, person_b_belief: float) -> dict:
        """
        Memory Conformity: Two people discuss, both windows open, both weld each other's details.
        """
        # After discussion, both beliefs move toward each other
        avg = (person_a_belief + person_b_belief) / 2
        return {
            "person_a_before": person_a_belief,
            "person_b_before": person_b_belief,
            "person_a_after": avg,
            "person_b_after": avg,
            "mechanism": "Two reconsolidation windows open, both weld each other's false details",
            "fix": "Independent recall BEFORE discussion — Write down memory alone first",
        }

    def ai_edited_image(self, media_type: str = "image") -> dict:
        """
        AI-Edited Images: Vivid cue drives completion, 2.05x false memories vs control.
        Conversational AI: Trusted suggester during labile window, >3x false.
        """
        multipliers = {"image": 1.5, "video": 2.05, "chatbot": 3.0}
        mult = multipliers.get(media_type, 1.5)
        return {
            "media_type": media_type,
            "multiplier": mult,
            "description": f"AI {media_type} increases false memories {mult}x vs control",
            "mechanism": "Vivid cue (To adapter) drives CA3 Pattern Completion, fills in false details",
            "fix": "Label AI media, corroborate with real photos, source questions (T2)",
        }

if __name__ == "__main__":
    g = Glitch2Misinformation()
    print("=== Glitch 2: Misinformation, PFC High (85) ===")
    true_e = Engram(fact="Car was red", stability=5.0, retention=0.85)
    r1 = g.misinformation_effect(true_e, "Car was blue (misleading question)", pfc=85)
    print(f"  Winner: {r1['winner']}, Outcome: {r1['outcome']}")
    print(f"  Suggestion: Q={r1['suggestion_adapter']['quality']}, S={r1['suggestion_adapter']['strength']}")
    print(f"  Photo: Q={r1['photo_adapter']['quality']}, S={r1['photo_adapter']['strength']}")

    print("\n=== Glitch 2: Misinformation, PFC Low (40) ===")
    true_e2 = Engram(fact="Car was red", stability=5.0, retention=0.85)
    r2 = g.misinformation_effect(true_e2, "Car was blue", pfc=40)
    print(f"  Winner: {r2['winner']}, Outcome: {r2['outcome']}")

    print("\n=== Memory Conformity ===")
    r3 = g.memory_conformity(person_a_belief=0.90, person_b_belief=0.30)
    print(f"  A: {r3['person_a_before']:.2f} -> {r3['person_a_after']:.2f}, B: {r3['person_b_before']:.2f} -> {r3['person_b_after']:.2f}")

    print("\n=== AI Edited Image ===")
    for media in ["image", "video", "chatbot"]:
        r = g.ai_edited_image(media)
        print(f"  {media}: {r['multiplier']}x false memories")