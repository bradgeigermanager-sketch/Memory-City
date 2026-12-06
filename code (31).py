"""
glitches/sleep_mood.py — S6 Glitch 7: Sleep, Mood, Language, Fame
Stage: Stage 4 + Bridge 2 + 6 | Loop: Loop 2 + 4
Adapter: protein-to-permanence (To), language adapter
Repo: FSRS (Sleep) + BeliefSim (Mood) + Transformers (Language)
Quest: Q3
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState

@dataclass
class Glitch7SleepMood:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def sleep_deprivation(self, hours_slept: float, engram: Engram) -> dict:
        """Sleep Loss: No transfer, Index overload, Inspector tired, Gist wins."""
        if hours_slept >= 7:
            effect = "Adequate sleep: Transfer works, PFC restored, Inspector works"
            engram.stability *= 1.1
            pfc_after = min(90, self.chemical.pfc + 10)
        elif hours_slept >= 4:
            effect = "Partial sleep: Transfer partial, PFC reduced"
            engram.stability *= 0.95
            pfc_after = max(30, self.chemical.pfc - 10)
        else:
            effect = "Severe sleep loss: No transfer, Index overload, Inspector offline, False Memory ↑"
            engram.stability *= 0.80
            pfc_after = max(20, self.chemical.pfc - 30)
            engram.is_false = True  # Sleep loss can create false memory via gist
        return {
            "hours_slept": hours_slept,
            "effect": effect,
            "stability_after": engram.stability,
            "pfc_after": pfc_after,
            "is_false": engram.is_false,
            "fix": "Sleep 7-9h, Spacing, Testing (T1)",
        }

    def mood_congruent(self, mood: str, engram: Engram) -> dict:
        """Mood-Congruent Memory: Mood at retrieval biases re-welding."""
        # Mood: "sad" -> Recall sad memories, weld sad detail
        # Mood: "happy" -> Recall happy memories
        if mood.lower() == "sad":
            engram.emotional_charge = min(1.0, engram.emotional_charge + 0.20)
            bias = "Sad mood -> Recall sad memories, Weld sad detail into neutral memory"
        elif mood.lower() == "happy":
            engram.emotional_charge = max(0.0, engram.emotional_charge - 0.10)
            bias = "Happy mood -> Recall happy memories"
        else:
            bias = "Neutral mood -> No bias"
        return {"mood": mood, "bias": bias, "emotional_charge": engram.emotional_charge}

    def bilingual_memory(self, language_encoded: str, language_retrieved: str) -> dict:
        """
        Bilingual Autobiographical Memory: Language = Adapter.
        Memories encoded in English use English adapter.
        Retrieval in Spanish requires English -> Spanish translation.
        Code-switching = Switching adapters mid-sentence.
        Two adapters = Two retrieval routes = Better recall.
        """
        if language_encoded == language_retrieved:
            recall = 0.85
            explanation = "Same language: Same adapter, Direct retrieval, High recall"
        else:
            recall = 0.60
            explanation = "Different language: Need translation (English adapter -> Spanish adapter), Lower recall, More errors"
        # Code-switching: Using both languages = Two adapters = Better recall
        code_switch_recall = 0.90
        return {
            "encoded_in": language_encoded,
            "retrieved_in": language_retrieved,
            "recall_same_language": recall,
            "recall_code_switch": code_switch_recall,
            "explanation": explanation + " | Code-switching: Two adapters = Two routes = Better recall (0.90)",
            "adapter_analogy": "Language = Adapter. Code-switching = Switching adapters.",
        }

    def false_fame(self, name: str, familiarity: float) -> dict:
        """False Fame Effect: Familiar name feels famous, even if not famous."""
        # Familiarity from repeated exposure, not fame
        feels_famous = familiarity > 0.60
        return {
            "name": name,
            "familiarity": familiarity,
            "feels_famous": feels_famous,
            "is_actually_famous": False,
            "explanation": "False Fame: Familiarity (from repetition) feels like Fame. Familiarity != Fame.",
        }

if __name__ == "__main__":
    from types import Engram
    g = Glitch7SleepMood()
    e = Engram(fact="Exam facts", stability=10.0)
    r1 = g.sleep_deprivation(hours_slept=3, engram=e)
    print(f"Sleep 3h: Effect={r1['effect']}")
    print(f"Stability={r1['stability_after']:.2f}, PFC After={r1['pfc_after']:.0f}, Is False={r1['is_false']}")
    print("\n=== Mood Congruent ===")
    e2 = Engram(fact="Neutral event", emotional_charge=0.30)
    r2 = g.mood_congruent(mood="sad", engram=e2)
    print(f"Mood Sad: Bias={r2['bias']}, Emotional Charge={r2['emotional_charge']:.2f}")
    print("\n=== Bilingual ===")
    r3 = g.bilingual_memory(language_encoded="English", language_retrieved="Spanish")
    print(f"Encoded English, Retrieved Spanish: Recall={r3['recall_same_language']:.2f}")
    print(f"Code-Switch Recall={r3['recall_code_switch']:.2f}")
    print(f"Explanation: {r3['explanation']}")