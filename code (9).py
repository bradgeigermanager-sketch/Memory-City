"""
conceptual/metacognition.py — S2C Metacognition
Repo: MINERVA 2 (Echo = Vividness) + BeliefSim (Belief)
Bridge: Bridge 6 Source
Loop: Loop 4 Source
"""

from dataclasses import dataclass

@dataclass
class Inspector:
    """PFC Inspector — S1C PFC in Conceptual terms."""
    pfc: float = 80.0
    cortisol: float = 20.0

    def effective_pfc(self) -> float:
        tax = max(0.1, 1.0 - (self.cortisol / 100.0) * 0.8)
        return self.pfc * tax

    def check_source(self, vividness: float, detail: float, coherence: float, plausibility: float) -> tuple[str, float]:
        """
        Returns (source_tag, confidence).
        Inspector uses heuristics, not logic. All 4 can be faked.
        """
        score = (vividness + detail + coherence + plausibility) / 4.0
        eff = self.effective_pfc() / 100.0
        threshold = 0.5 + (1 - eff) * 0.3
        if score > threshold:
            return ("Perceived", score)
        else:
            return ("???", score)

def confidence_from_vividness(vividness: float, social_approval: float = 0.0, pfc: float = 80.0) -> float:
    """
    S2C: Confidence = Vividness + Social - PFC Correction
    Accuracy NOT in formula. That is the point.
    """
    # High PFC calibrates confidence (closer to accuracy)
    # Low PFC: Confidence = Vividness + Social (uncalibrated)
    pfc_factor = max(0.1, pfc / 80.0)
    if pfc > 60:
        # Calibrated: Confidence is tempered by PFC
        confidence = vividness * 0.7 + social_approval * 0.1 + pfc_factor * 0.1
    else:
        # Uncalibrated: Vivid + Social = Confident, even if false
        confidence = vividness * 0.8 + social_approval * 0.2
    return max(0.05, min(0.98, confidence))

def check_source(vividness: float, detail: float, coherence: float, plausibility: float, pfc: float = 80.0, cortisol: float = 20.0) -> tuple[str, float]:
    inspector = Inspector(pfc=pfc, cortisol=cortisol)
    return inspector.check_source(vividness, detail, coherence, plausibility)