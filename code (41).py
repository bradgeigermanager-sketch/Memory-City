"""
glitches/sleep_mood.py — S6 Glitch 7: Sleep, Mood, Language, Fame
Stage: S3 Stage 4 Transfer + S4 Bridge 2 + Bridge 6
Bridge: Bridge 2 Consolidation + Bridge 6 Source
Adapter: protein-to-permanence, language-to-memory (Language = Adapter)
Repo: FSRS + BeliefSim
Quest: Q3
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState

@dataclass
class Glitch7SleepMood:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def sleep_loss(self, hours: float, pfc: float = 80.0) -> dict:
        """
        Sleep Loss: No transfer + Inspector tired + Gist wins.
        """
        if hours >= 7:
            transfer = "Good"
            pfc_effect = 0
            false_risk = 0.10
        elif hours >= 5:
            transfer = "Partial"
            pfc_effect = -15
            false_risk = 0.30
        else:
            transfer = "Poor — No Late LTP"
            pfc_effect = -30
            false_risk = 0.60
        new_pfc = max(20, pfc + pfc_effect)
        return {
            "hours": hours,
            "transfer": transfer,
            "pfc_before": pfc,
            "pfc_after": new_pfc,
            "false_risk": false_risk,
            "mechanism": "No sleep = No protein = No Late LTP + PFC offline = Gist wins, False wins",
            "fix": "Sleep 7-9h, Spacing, Testing (T1)",
        }

    def mood_congruent(self, mood: str, memory_valence: str) -> dict:
        """
        Mood-Congruent Memory: Mood at retrieval biases re-welding.
        Sad mood -> Recall sad memories -> Re-weld with sad bias -> More sad next time.
        """
        congruent = mood.lower() == memory_valence.lower()
        if congruent:
            recall_boost = 1.5
            outcome = "Mood-Congruent: Sad mood recalls sad memories more easily, re-welds with sad bias"
        else:
            recall_boost = 0.7
            outcome = "Mood-Incongruent: Sad mood recalls happy memories less easily"
        return {
            "mood": mood,
            "memory_valence": memory_valence,
            "congruent": congruent,
            "recall_boost": recall_boost,
            "outcome": outcome,
            "fix": "Mood repair before recall, or note mood bias in source check",
        }

    def bilingual(self, encode_lang: str, retrieve_lang: str) -> dict:
        """
        Bilingual Autobiographical Memory: Language = Adapter.
        Memories encoded in English use English adapter. Retrieval in Spanish requires translation.
        Code-switching = Switching adapters mid-sentence. Two adapters = Two routes = Better recall.
        """
        if encode_lang == retrieve_lang:
            return {
                "encode_lang": encode_lang,
                "retrieve_lang": retrieve_lang,
                "fidelity": 0.90,
                "description": "Same language: High fidelity, one adapter",
            }
        else:
            return {
                "encode_lang": encode_lang,
                "retrieve_lang": retrieve_lang,
                "fidelity": 0.65,
                "description": "Different language: Lower fidelity, need translation (English adapter -> Spanish adapter)",
                "code_switching_bonus": "Code-switching (mixing languages) gives two adapters for same memory = Better recall",
            }

    def false_fame(self, familiar_name: str, is_famous: bool) -> dict:
        """
        False Fame Effect: Familiar name feels famous, even if not.
        Familiarity (from prior exposure) -> "Famous" judgment, even if name was from non-famous list.
        """
        if is_famous:
            judgment = "Famous (Correct)"
            confidence = 0.85
        else:
            judgment = "Famous (False — Familiarity misattributed to Fame)"
            confidence = 0.70
        return {
            "name": familiar_name,
            "is_famous": is_famous,
            "judgment": judgment,
            "confidence": confidence,
            "mechanism": "Familiarity (MINERVA 2 Echo) misattributed to Fame (Source Error)",
            "fix": "Source Question: 'Where did you see this name? Famous list or non-famous list?'",
        }

if __name__ == "__main__":
    g = Glitch7SleepMood()
    print("=== Glitch 7: Sleep Loss ===")
    for hours in [8, 5, 2]:
        r = g.sleep_loss(hours=hours, pfc=80)
        print(f"  {hours}h: Transfer={r['transfer']}, PFC {r['pfc_before']:.0f}->{r['pfc_after']:.0f}, False Risk={r['false_risk']:.2f}")
    print("\n=== Glitch 7: Mood Congruent ===")
    r1 = g.mood_congruent(mood="Sad", memory_valence="Sad")
    print(f"  Sad + Sad: Boost={r1['recall_boost']:.1f}, {r1['outcome']}")
    print("\n=== Glitch 7: Bilingual ===")
    r2 = g.bilingual(encode_lang="English", retrieve_lang="Spanish")
    print(f"  EN -> ES: Fidelity={r2['fidelity']:.2f}, {r2['description']}")
    print(f"  Bonus: {r2['code_switching_bonus']}")
    print("\n=== Glitch 7: False Fame ===")
    r3 = g.false_fame("John Smith", is_famous=False)
    print(f"  {r3['name']}: {r3['judgment']}, Confidence={r3['confidence']:.2f}")