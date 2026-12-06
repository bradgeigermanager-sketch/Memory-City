"""
glitches/misinformation.py — S6 Glitch 2: Misinformation, Social, AI
Stage: Stage 5 Reassembly | Bridge: Bridge 3 + Bridge 6 | Loop: Loop 4 Source
Adapter: suggestion-to-imagination (From) — Low Quality (0.40), High Strength (0.85)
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

    def misinformation_effect(self, engram: Engram, misleading_info: str, pfc: float = None) -> dict:
        """
        Misinformation Effect: Reconsolidation window welds misleading info.
        NOT lying. Memory actually changes.
        """
        pfc = pfc if pfc is not None else self.chemical.pfc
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
        # Interference: Suggestion degrades Photo
        photo_adapter.interfere(suggestion_adapter, strength=0.5)

        # Weld false detail into Engram (reconsolidation)
        engram.is_false = True
        engram.source_tag = SourceTag.UNKNOWN
        engram.confidence = min(0.98, engram.confidence + 0.15)
        # Stability stays — false trace feels as strong as true
        engram.update_adapter_from_fsrs()

        return {
            "original_fact": engram.fact,
            "misleading_info": misleading_info,
            "new_fact": f"{engram.fact} [FALSE: {misleading_info}]",
            "is_false": True,
            "confidence": engram.confidence,
            "photo_adapter_quality_after": photo_adapter.quality,
            "suggestion_adapter": {"quality": suggestion_adapter.quality, "strength": suggestion_adapter.strength},
            "explanation": "Misinformation is reconsolidation, not lying. Window opens, false detail welds in.",
            "fix": "Corroboration (Photo) + Source Question ('Where did I see this?') + Sleep (PFC Restore)",
        }

    def memory_conformity(self, agent_a_belief: float, agent_b_belief: float) -> dict:
        """Memory Conformity: Two windows open, two people converge to same (wrong) memory."""
        converged = (agent_a_belief + agent_b_belief) / 2
        return {
            "agent_a": agent_a_belief,
            "agent_b": agent_b_belief,
            "converged": converged,
            "explanation": "Two people discuss, both reconsolidate, both end up with same false memory.",
        }

    def ai_edited_image(self, engram: Engram) -> dict:
        """AI-Edited Images: Vivid cue drives completion, 2.05x control false memories."""
        engram.vividness = min(0.98, engram.vividness + 0.20)
        engram.confidence = min(0.98, engram.confidence + 0.15)
        return {
            "multiplier": 2.05,
            "vividness_after": engram.vividness,
            "confidence_after": engram.confidence,
            "explanation": "AI image is vivid cue -> CA3 Pattern Completion -> False memory feels real.",
        }

    def conversational_ai(self, engram: Engram) -> dict:
        """Conversational AI: Trusted suggester during labile window, >3x false memories."""
        engram.is_false = True
        engram.confidence = min(0.98, engram.confidence + 0.20)
        return {
            "multiplier": 3.0,
            "is_false": True,
            "confidence": engram.confidence,
            "explanation": "Chatbot is trusted suggester (like Sara, like authority) -> DA Burst -> Welding.",
        }

if __name__ == "__main__":
    from types import Engram
    g = Glitch2Misinformation()
    e = Engram(fact="I was smiling at birthday", stability=5.0, confidence=0.60)
    r1 = g.misinformation_effect(e, misleading_info="You bawled when clown scared you", pfc=80)
    print(f"Original: {r1['original_fact']}")
    print(f"Misleading: {r1['misleading_info']}")
    print(f"Is False: {r1['is_false']}, Confidence: {r1['confidence']:.2f}")
    print(f"Photo Adapter Quality After: {r1['photo_adapter_quality_after']:.2f} (degraded by suggestion)")
    print(f"Fix: {r1['fix']}")
    print("\n=== Memory Conformity ===")
    r2 = g.memory_conformity(0.80, 0.30)
    print(f"  A={r2['agent_a']:.2f}, B={r2['agent_b']:.2f} -> Converged={r2['converged']:.2f}")
    print("\n=== AI Edited Image (2.05x) ===")
    e2 = Engram(fact="Beach", vividness=0.60, confidence=0.60)
    r3 = g.ai_edited_image(e2)
    print(f"  Multiplier={r3['multiplier']}x, Vividness={r3['vividness_after']:.2f}, Confidence={r3['confidence_after']:.2f}")