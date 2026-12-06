"""
bridges/bridges.py — S4 Six Bridges
Each Bridge = Adapter Pair (To + From) — S8
Each Bridge connects Chemical (S1) to Conceptual (S2) via Stages (S3)

Bridge 1: Encoding — Glutamate <-> Meaning
Bridge 2: Consolidation — Protein <-> Permanence
Bridge 3: Retrieval — Reactivation <-> Re-experiencing
Bridge 4: Dopamine — Error <-> Motivation
Bridge 5: Cortisol — Threat <-> Threat Meaning
Bridge 6: Source — PFC <-> Source Tag / Belief (MOST IMPORTANT)
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, Adapter, SourceTag
sys.path.append("src/conceptual")
from metacognition import Inspector

# ──────────────────────────────────────────────
# Bridge 1: Encoding
# ──────────────────────────────────────────────

@dataclass
class Bridge1Encoding:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def to_conceptual(self, glutamate: float, ca2: float) -> dict:
        """
        To: Chemical -> Conceptual
        Glutamate + Ca2+ -> "This matters, I'm taking it in"
        """
        if ca2 > 60:
            meaning = "This matters, I'm taking it in deeply"
            quality = 0.85
        elif ca2 > 30:
            meaning = "This is somewhat important"
            quality = 0.60
        else:
            meaning = "This is background noise"
            quality = 0.30
        return {"meaning": meaning, "quality": quality, "adapter": "glutamate-to-meaning"}

    def from_conceptual(self, meaning: str, attention: float) -> dict:
        """
        From: Conceptual -> Chemical
        "This matters" -> Attention ↑ -> Glutamate ↑
        """
        if "matters" in meaning.lower() or "important" in meaning.lower():
            glutamate = min(100, 60 + attention * 0.4)
        else:
            glutamate = max(10, attention * 0.3)
        return {"glutamate": glutamate, "adapter": "meaning-to-glutamate"}

    def translate(self, engram: Engram, direction: str) -> dict:
        if direction == "to":
            return self.to_conceptual(glutamate=engram.ca2, ca2=engram.ca2)
        else:
            return self.from_conceptual(meaning=engram.fact, attention=self.chemical.ap)

# ──────────────────────────────────────────────
# Bridge 2: Consolidation
# ──────────────────────────────────────────────

@dataclass
class Bridge2Consolidation:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def to_conceptual(self, protein: float, slept: bool) -> dict:
        """To: Protein + Sleep -> "It settled, feels solid" """
        if protein >= 20 and slept:
            permanence = "It settled, feels solid, permanent"
            quality = 0.90
        elif protein >= 20:
            permanence = "It might settle if I sleep"
            quality = 0.60
        else:
            permanence = "It will fade, no protein"
            quality = 0.30
        return {"permanence": permanence, "quality": quality, "adapter": "protein-to-permanence"}

    def from_conceptual(self, need_to_remember: str) -> dict:
        """From: "I need to remember this" -> Rehearsal -> Protein"""
        if "need" in need_to_remember.lower() or "important" in need_to_remember.lower():
            protein_gain = 15
        else:
            protein_gain = 5
        return {"protein_gain": protein_gain, "adapter": "permanence-to-protein"}

    def consolidate(self, engram: Engram, slept: bool, hours: float = 8.0) -> Engram:
        """
        Full Bridge 2: Protein + Sleep -> Late LTP
        If Protein >=20 + Sleep -> Early -> Late, Stability x1.1
        Else -> Decay
        """
        if slept and engram.protein >= 20:
            engram.stability *= 1.1
            engram.protein = min(60, engram.protein + hours * 3.75)
        else:
            engram.stability *= 0.9
        engram.update_retention(engram.last_review_day)
        engram.update_adapter_from_fsrs()
        return engram

# ──────────────────────────────────────────────
# Bridge 3: Retrieval
# ──────────────────────────────────────────────

@dataclass
class Bridge3Retrieval:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def to_conceptual(self, reactivation: float) -> dict:
        """To: Neocortex reactivation -> "I can see it" """
        if reactivation > 0.80:
            experience = "I can see it vividly, I can re-experience it"
            quality = 0.90
        elif reactivation > 0.50:
            experience = "I can vaguely recall it"
            quality = 0.60
        else:
            experience = "I can't recall it, it's gone"
            quality = 0.30
        return {"experience": experience, "quality": quality, "adapter": "reactivation-to-re-experiencing"}

    def from_conceptual(self, cue: str) -> dict:
        """From: Cue word -> CA3 Completion -> Reactivation"""
        return {"cue": cue, "adapter": "cue-to-reactivation", "action": "CA3 Pattern Completion triggered"}

    def retrieve(self, cue: str, engram: Engram) -> dict:
        """Full Bridge 3: Cue -> Reactivation -> Re-experiencing"""
        reactivation = engram.echo_strength
        to_result = self.to_conceptual(reactivation)
        from_result = self.from_conceptual(cue)
        return {
            "cue": cue,
            "reactivation": reactivation,
            "experience": to_result["experience"],
            "quality": to_result["quality"],
            "from": from_result,
        }

# ──────────────────────────────────────────────
# Bridge 4: Dopamine
# ──────────────────────────────────────────────

@dataclass
class Bridge4Dopamine:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def to_conceptual(self, prediction_error: float) -> dict:
        """To: Prediction Error -> "Wow, need to update" """
        if prediction_error > 20:
            motivation = "Wow, need to update! Surprise!"
            quality = 0.90
        elif prediction_error > 0:
            motivation = "Slightly surprising, maybe update"
            quality = 0.60
        elif prediction_error == 0:
            motivation = "As expected, no need to update"
            quality = 0.30
        else:
            motivation = "Worse than expected, avoid this"
            quality = 0.60
        return {"motivation": motivation, "quality": quality, "adapter": "error-to-motivation"}

    def from_conceptual(self, motivation: str) -> dict:
        """From: "I want to learn" -> Attention to surprise"""
        if "want" in motivation.lower() or "learn" in motivation.lower():
            attention_to_error = 80
        else:
            attention_to_error = 30
        return {"attention_to_error": attention_to_error, "adapter": "motivation-to-error"}

    def update(self, expected: float, actual: float) -> dict:
        """Full Bridge 4: Expectation -> Actual -> Error -> Dopamine -> Plasticity"""
        error = actual - expected
        to_result = self.to_conceptual(error)
        # Dopamine update
        if error > 0:
            new_da = min(100, self.chemical.dopamine + error * 0.5)
        elif error < 0:
            new_da = max(0, self.chemical.dopamine + error * 0.5)
        else:
            new_da = self.chemical.dopamine
        self.chemical.dopamine = new_da
        return {
            "error": error,
            "motivation": to_result["motivation"],
            "new_dopamine": new_da,
            "plasticity_multiplier": max(0.2, new_da / 50.0),
        }

# ──────────────────────────────────────────────
# Bridge 5: Cortisol
# ──────────────────────────────────────────────

@dataclass
class Bridge5Cortisol:
    chemical: ChemicalState = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()

    def to_conceptual(self, cortisol: float) -> dict:
        """To: Cortisol -> "I'm not safe, focus on threat" """
        if cortisol > 70:
            meaning = "I'm not safe, focus on threat, ignore detail"
            quality = 0.90  # High cortisol correctly signals threat, but narrows lens
        elif cortisol > 40:
            meaning = "I'm somewhat stressed, be alert"
            quality = 0.70
        else:
            meaning = "I'm safe, I can think broadly"
            quality = 0.80
        return {"meaning": meaning, "quality": quality, "adapter": "cortisol-to-threat-meaning"}

    def from_conceptual(self, threat: str) -> dict:
        """From: "This is dangerous" -> HPA Axis -> Cortisol"""
        if "danger" in threat.lower() or "threat" in threat.lower() or "fear" in threat.lower():
            cortisol_gain = 30
        else:
            cortisol_gain = 5
        new_cortisol = min(100, self.chemical.cortisol + cortisol_gain)
        self.chemical.cortisol = new_cortisol
        return {"cortisol_gain": cortisol_gain, "new_cortisol": new_cortisol, "adapter": "threat-to-cortisol"}

    def tax(self) -> dict:
        """Bridge 5 tax: Cortisol -> Hippocampus OFF, PFC OFF, Amygdala ON"""
        tax = self.chemical.cortisol_tax()
        return {
            "cortisol": self.chemical.cortisol,
            "tax": tax,
            "hippocampus_effective": self.chemical.hippocampus * tax,
            "pfc_effective": self.chemical.pfc_effective(),
            "amygdala_boost": 1.0 + (self.chemical.cortisol / 100.0) * 0.5,
            "description": "High cortisol = Hippocampus suppressed, PFC offline, Amygdala boosted",
        }

# ──────────────────────────────────────────────
# Bridge 6: Source — MOST IMPORTANT
# ──────────────────────────────────────────────

@dataclass
class Bridge6Source:
    chemical: ChemicalState = None
    inspector: Inspector = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()
        if self.inspector is None:
            self.inspector = Inspector(pfc=self.chemical.pfc, cortisol=self.chemical.cortisol)

    def to_conceptual(self, vividness: float, detail: float, coherence: float, plausibility: float) -> dict:
        """
        To: PFC Activity -> "Real or Imagined?"
        Inspector checks 4 heuristics. All 4 can be faked.
        """
        # Update inspector with current PFC/Cortisol
        self.inspector.pfc = self.chemical.pfc
        self.inspector.cortisol = self.chemical.cortisol
        source_tag, score = self.inspector.check_source(vividness, detail, coherence, plausibility)
        return {
            "source_tag": source_tag,
            "score": score,
            "adapter": "pfc-to-source-tag",
            "inspector_effective_pfc": self.inspector.effective_pfc(),
        }

    def from_conceptual(self, source_tag: str) -> dict:
        """
        From: Source Tag -> Belief
        Tag = Perceived -> Belief True
        Tag = Imagined/Dreamed/Told -> Belief Lower
        Tag = ??? -> Belief = Confidence (rubber-stamp)
        """
        if source_tag == "Perceived":
            belief = 0.90
        elif source_tag in ["Imagined", "Dreamed", "Told"]:
            belief = 0.30
        else:  # ??? — Rubber-stamp: Belief = Confidence (which is Vividness)
            belief = 0.80  # Dangerous: No tag -> Belief high anyway
        return {"belief": belief, "adapter": "source-tag-to-belief"}

    def check(self, engram: Engram, vividness: float = None, detail: float = None, coherence: float = None, plausibility: float = None) -> dict:
        """
        Full Bridge 6: Check Engram's Source
        Returns: {source_tag, belief, alignment, outcome}
        This is the function used in Q1 Turn 4, Q4, Q7, Q8.
        """
        vividness = vividness if vividness is not None else engram.vividness
        detail = detail if detail is not None else 0.70  # Default detail
        coherence = coherence if coherence is not None else engram.coherence
        plausibility = plausibility if plausibility is not None else 0.70

        to_result = self.to_conceptual(vividness, detail, coherence, plausibility)
        source_tag_str = to_result["source_tag"]
        from_result = self.from_conceptual(source_tag_str)

        # Source Score formula (consistent across all quests):
        # Source Score = PFC - Cortisol/2 - 20 if Tag Lost
        source_lost = engram.source_tag == SourceTag.UNKNOWN
        source_score = self.chemical.source_score(source_lost=source_lost)

        # Outcome based on Source Score + Is False
        if engram.is_false and source_score > 60:
            outcome = "WIN — Inspector catches error, Nonbelieved or Corrected"
            belief = 0.20
        elif engram.is_false and source_score > 40:
            outcome = "DRAW — Nonbelieved Memory: Vivid but Not Believed"
            belief = 0.30
        elif engram.is_false:
            outcome = "LOSE — Inspector offline, False becomes Belief"
            belief = 0.95
        else:
            outcome = "WIN — True trace, Inspector confirms"
            belief = from_result["belief"]

        # Alignment: Confidence vs Accuracy
        alignment = 100 - abs(engram.confidence * 100 - engram.accuracy * 100)

        return {
            "source_tag": source_tag_str,
            "source_score": source_score,
            "belief": belief,
            "alignment": alignment,
            "outcome": outcome,
            "inspector_effective_pfc": to_result["inspector_effective_pfc"],
            "adapter": "pfc-to-source-tag",
        }

    def rubber_stamp(self, engram: Engram) -> dict:
        """
        Rubber-Stamp: PFC <50 -> Inspector fails, accepts any trace.
        This is what happens in Q1 Lose, Q4 Intrusion, Q7 Leading.
        """
        return {
            "source_tag": "Perceived (Rubber-Stamped)",
            "belief": 0.95,
            "reason": f"PFC {self.chemical.pfc:.0f} <50 -> Inspector offline -> Rubber-Stamp",
            "outcome": "LOSE — False accepted as True",
        }

# ──────────────────────────────────────────────
# Bridges — All 6 Together
# ──────────────────────────────────────────────

@dataclass
class Bridges:
    chemical: ChemicalState = None
    b1: Bridge1Encoding = None
    b2: Bridge2Consolidation = None
    b3: Bridge3Retrieval = None
    b4: Bridge4Dopamine = None
    b5: Bridge5Cortisol = None
    b6: Bridge6Source = None

    def __post_init__(self):
        if self.chemical is None:
            self.chemical = ChemicalState()
        if self.b1 is None:
            self.b1 = Bridge1Encoding(chemical=self.chemical)
        if self.b2 is None:
            self.b2 = Bridge2Consolidation(chemical=self.chemical)
        if self.b3 is None:
            self.b3 = Bridge3Retrieval(chemical=self.chemical)
        if self.b4 is None:
            self.b4 = Bridge4Dopamine(chemical=self.chemical)
        if self.b5 is None:
            self.b5 = Bridge5Cortisol(chemical=self.chemical)
        if self.b6 is None:
            self.b6 = Bridge6Source(chemical=self.chemical)

    def check_all(self, engram: Engram) -> dict:
        """Check all bridges for one Engram — for Dashboard."""
        return {
            "bridge1": self.b1.translate(engram, "to"),
            "bridge2": self.b2.to_conceptual(protein=engram.protein, slept=True),
            "bridge3": self.b3.retrieve(cue=engram.fact, engram=engram),
            "bridge4": self.b4.to_conceptual(prediction_error=10),
            "bridge5": self.b5.to_conceptual(cortisol=self.chemical.cortisol),
            "bridge6": self.b6.check(engram),
        }

# --- Test ---
if __name__ == "__main__":
    from types import Engram, ChemicalState, SourceTag
    chem = ChemicalState(pfc=80, cortisol=20)
    bridges = Bridges(chemical=chem)

    print("=== Bridge 6: Source Check — True Trace, PFC High ===")
    true_engram = Engram(fact="I was smiling", stability=5.0, retention=0.85, confidence=0.70, vividness=0.70)
    r1 = bridges.b6.check(true_engram)
    print(f"  Source Tag={r1['source_tag']}, Score={r1['source_score']:.1f}, Belief={r1['belief']:.2f}, Outcome={r1['outcome']}")

    print("\n=== Bridge 6: Source Check — False Trace, PFC High (85) ===")
    false_engram = Engram(fact="I cried", stability=5.0, retention=0.0, confidence=0.85, vividness=0.85, is_false=True, source_tag=SourceTag.UNKNOWN)
    chem.pfc = 85
    r2 = bridges.b6.check(false_engram)
    print(f"  Source Tag={r2['source_tag']}, Score={r2['source_score']:.1f}, Belief={r2['belief']:.2f}, Outcome={r2['outcome']}")

    print("\n=== Bridge 6: Source Check — False Trace, PFC Low (40) ===")
    chem.pfc = 40
    chem.cortisol = 85
    r3 = bridges.b6.check(false_engram)
    print(f"  Source Tag={r3['source_tag']}, Score={r3['source_score']:.1f}, Belief={r3['belief']:.2f}, Outcome={r3['outcome']}")

    print("\n=== Bridge 4: Dopamine ===")
    r4 = bridges.b4.update(expected=50, actual=80)
    print(f"  Error={r4['error']:.0f}, Motivation={r4['motivation']}, New DA={r4['new_dopamine']:.1f}")

    print("\n=== Bridge 5: Cortisol Tax ===")
    r5 = bridges.b5.tax()
    print(f"  Cortisol={r5['cortisol']:.0f}, Tax={r5['tax']:.2f}, PFC Effective={r5['pfc_effective']:.1f}")