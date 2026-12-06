"""
loops/loop_emotion.py — S5 Loop 3: Emotion — Tag And Prioritize
Repo: BeliefSim (Event -> Tag)
Bridge: Bridge 5 Cortisol (part)
Adapter: event-to-tag (To), tag-to-priority (From)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import ChemicalState, Engram

@dataclass
class Loop3Emotion:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def tag(self, engram: Engram, emotional_intensity: float) -> Engram:
        """
        Amygdala tags Engram with emotional value.
        Tag -> More Sleep Replay -> Stronger Trace -> More Intrusive Replay -> Stronger Tag
        """
        engram.emotional_charge = min(1.0, emotional_intensity / 100.0)
        # Tag boosts Stability (emotional memories are stronger)
        engram.stability *= (1.0 + engram.emotional_charge * 0.5)
        # Tag boosts Amygdala
        self.chemical.amygdala = min(100, self.chemical.amygdala + emotional_intensity * 0.2)
        engram.update_adapter_from_fsrs()
        return engram

    def step(self, event: str, emotional_intensity: float, engram: Engram = None) -> dict:
        """One loop step: Event -> Tag -> Priority -> Replay -> Stronger Tag"""
        if engram:
            engram = self.tag(engram, emotional_intensity)
        # Priority: Higher emotional charge = More Sleep Replay, More Intrusion
        priority = emotional_intensity / 100.0
        replay_count = int(priority * 5)  # 0-5 replays per night
        intrusion_risk = priority * (1.0 - self.chemical.pfc / 100.0)  # Low PFC + High Emotion = Intrusion
        return {
            "event": event,
            "emotional_intensity": emotional_intensity,
            "priority": priority,
            "replay_count": replay_count,
            "intrusion_risk": intrusion_risk,
            "engram_stability": engram.stability if engram else None,
            "loop": "Event -> Tag -> More Replay -> Stronger Trace -> More Intrusion -> Stronger Tag",
        }

def emotion_loop(event: str, emotional_intensity: float, chemical: ChemicalState = None) -> dict:
    loop = Loop3Emotion(chemical=chemical or ChemicalState())
    return loop.step(event, emotional_intensity)

# --- Test ---
if __name__ == "__main__":
    from types import Engram
    loop = Loop3Emotion()
    e = Engram(fact="Car crash", stability=2.0)
    r1 = loop.step("Car crash", emotional_intensity=90, engram=e)
    print(f"Event: {r1['event']}, Intensity={r1['emotional_intensity']:.0f}")
    print(f"Priority={r1['priority']:.2f}, Replay Count={r1['replay_count']}, Intrusion Risk={r1['intrusion_risk']:.2f}")
    print(f"Stability after tag: {r1['engram_stability']:.2f} (was 2.0, boosted by emotion)")
    print(f"Loop: {r1['loop']}")