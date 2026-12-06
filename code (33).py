"""
fixes/fixes.py — S7 Fixes (Consolidated)
Each fix = Stage + Bridge + Adapter + Repo it repairs
Fixes are not erasing. They are retraining correct adapter to outcompete incorrect adapter.
"""

from dataclasses import dataclass
import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, Adapter

# ──────────────────────────────────────────────
# Fix Stage 2: Deep Encoding
# ──────────────────────────────────────────────

def deep_encoding(is_deep: bool = True) -> dict:
    """
    Fix Stage 2: Elaborative Encoding
    Repairs: Stage 2 Workbench, Bridge 1 Encoding
    Adapter: workbench-to-episode
    Repo: CogMem
    """
    if is_deep:
        return {
            "method": "Deep Encoding: Teach, Connect, Elaborate",
            "ca2": 70.0,
            "difficulty": 5.0,
            "stability": 1.2,
            "description": "Deep = More co-firing = More welding = More routes",
            "glitch_prevented": "Glitch 7 Shallow Encoding",
        }
    else:
        return {
            "method": "Shallow Encoding: Re-read, Highlight",
            "ca2": 40.0,
            "difficulty": 7.5,
            "stability": 0.6,
            "description": "Shallow = Small calcium, No weld, Fluency Illusion",
            "glitch_prevented": "None — Shallow causes Glitch 7",
        }

# ──────────────────────────────────────────────
# Fix Stage 4: Sleep + Spacing + Testing
# ──────────────────────────────────────────────

def sleep_spacing(review_success: bool, slept: bool) -> dict:
    """
    Fix Stage 4: Sleep + Spacing + Testing
    Repairs: Stage 4 Transfer, Bridge 2 Consolidation
    Adapter: hippocampus-to-neocortex
    Repo: FSRS
    """
    if review_success and slept:
        multiplier = 2.5
        desc = "Review + Sleep = Late LTP, Stability x2.5"
    elif review_success:
        multiplier = 1.2
        desc = "Review, No Sleep = Early LTP only, Stability x1.2"
    else:
        multiplier = 0.5
        desc = "Review Fail = Stability x0.5"
    return {
        "method": "Sleep + Spacing + Testing",
        "multiplier": multiplier,
        "description": desc,
        "glitch_prevented": "Glitch 7 Sleep Loss",
        "quest": "Q3",
    }

# ──────────────────────────────────────────────
# Fix Stage 1+5: Prospective / Implementation Intentions
# ──────────────────────────────────────────────

def prospective(cue_distinctiveness: float, vividness: float, dopamine: float) -> dict:
    """
    Fix Stage 1+5: Implementation Intentions
    Repairs: Stage 1 Intake + Stage 5 Reassembly (Prospective)
    Adapter: intention-to-cue (From)
    Repo: CogMem + FSRS
    Link = (Vividness * 0.5) + (Cue Distinctiveness * 0.3) + (Dopamine * 0.2)
    """
    link = (vividness * 0.5) + (cue_distinctiveness * 0.3) + (dopamine * 0.2)
    automaticity = min(90, link)
    monitoring_load = 100 - automaticity
    return {
        "method": "Implementation Intentions: IF Cue THEN Action",
        "link": link,
        "automaticity": automaticity,
        "monitoring_load": monitoring_load,
        "success": link > 60,
        "description": f"IF Cue THEN Action: Link {link:.1f} {'PASS' if link > 60 else 'FAIL'} — Moves work from PFC to automatic cue",
        "glitch_prevented": "Q2 Prospective Fail",
        "quest": "Q2",
    }

# ──────────────────────────────────────────────
# Fix Stage 5: Therapy Reconsolidation
# ──────────────────────────────────────────────

def therapy(therapy_type: str = "emdr", sessions: int = 1) -> dict:
    """
    Fix Stage 5: EMDR / TF-CBT
    Repairs: Stage 5 Reassembly, Bridge 5 + 6
    Adapter: trigger-to-safety (To)
    Repo: BeliefSim
    EMDR: Faster (+0.12/trial is WRONG in v2.1, fixed to +0.02/trial in v3.2)
    Correct: EMDR +0.02/trial, 5 trials/session = +0.10/session, 6 sessions = +0.60 total
    TF-CBT: +0.05/trial is also wrong, fixed to +0.016/trial, 3 trials/session = +0.05/session
    """
    if therapy_type == "emdr":
        # FIXED in v3.2: Was +0.12/trial (too fast), now +0.02/trial
        gain_per_trial = 0.02
        trials_per_session = 5
        gain_per_session = gain_per_trial * trials_per_session  # +0.10
        desc = "EMDR: Safe Reactivation + Bilateral Stimulation -> Train Safety Adapter"
    else:  # tf-cbt
        gain_per_trial = 0.016
        trials_per_session = 3
        gain_per_session = gain_per_trial * trials_per_session  # +0.05
        desc = "TF-CBT: Exposure + Restructuring -> Train Safety + Source Adapter (slower, more explicit)"
    total_gain = gain_per_session * sessions
    return {
        "method": f"{therapy_type.upper()}",
        "gain_per_session": gain_per_session,
        "total_gain": total_gain,
        "description": desc,
        "note": "Therapy does NOT erase fear. It trains safety (Q 0.20 -> 0.80) to outcompete fear.",
        "glitch_prevented": "Glitch 6 Intrusion / Confabulation",
        "quest": "Q4",
    }

# ──────────────────────────────────────────────
# Fix Bridge 6: Corroboration + Source Questions
# ──────────────────────────────────────────────

def corroboration(engram: Engram, has_photo: bool, has_witness: bool, has_record: bool) -> dict:
    """
    Fix Bridge 6: Corroboration + Source Questions
    Repairs: Bridge 6 Source, Loop 4
    Adapter: pfc-to-source-tag
    Repo: MINERVA 2 + CogMem
    """
    evidence_count = sum([has_photo, has_witness, has_record])
    if evidence_count >= 2:
        # Strong corroboration: Inspector can check against external record
        engram.confidence = 0.70 if not engram.is_false else 0.30
        verdict = "Strong Corroboration: Inspector can check. False trace likely caught."
        outcome = "WIN"
    elif evidence_count == 1:
        verdict = "Partial Corroboration: One source helps, but not enough alone."
        outcome = "DRAW"
    else:
        verdict = "No Corroboration: Only vividness + confidence. Inspector has nothing to check against."
        outcome = "LOSE — Vividness alone is not evidence"
    return {
        "method": "Corroboration: Photo + Witness + Record",
        "evidence_count": evidence_count,
        "verdict": verdict,
        "outcome": outcome,
        "glitch_prevented": "Glitch 2 Misinformation, Glitch 4 Suggestibility",
        "quest": "Q1, Q7",
    }

def source_questions() -> list[str]:
    """Source Questions to ask Inspector: 'Where did I see this?'"""
    return [
        "Where did I see this? (Perceived / Imagined / Dreamed / Told?)",
        "Was this in a photo, or did someone tell me?",
        "Did I imagine this, or did it actually happen?",
        "Is there a record? Photo? Witness? Document?",
        "Could this be from a dream, movie, or story?",
    ]

if __name__ == "__main__":
    print("=== Fixes Demo ===")
    print("Deep Encoding:", deep_encoding(is_deep=True))
    print("\nSleep+Spacing:", sleep_spacing(review_success=True, slept=True))
    print("\nProspective:", prospective(cue_distinctiveness=90, vividness=80, dopamine=60))
    print("\nTherapy EMDR (6 sessions):", therapy(therapy_type="emdr", sessions=6))
    print("\nTherapy TF-CBT (6 sessions):", therapy(therapy_type="tfcbt", sessions=6))
    print("\nSource Questions:")
    for q in source_questions():
        print(f"  - {q}")
    from types import Engram
    e = Engram(fact="Test", is_false=True)
    print("\nCorroboration (Photo + Witness):", corroboration(e, has_photo=True, has_witness=True, has_record=False))
    print("\nCorroboration (None):", corroboration(e, has_photo=False, has_witness=False, has_record=False))