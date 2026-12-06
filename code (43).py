"""
fixes/fixes.py — S7 Fixes (Consolidated)
Each Fix = Stage + Bridge + Adapter + Repo + Glitch it repairs

Fix 1: Deep Encoding -> Stage 2, Glitch 7 Shallow
Fix 2: Sleep + Spacing + Testing -> Stage 4, Glitch 7
Fix 3: Prospective / Implementation Intentions -> Stage 1+5, Q2 Fail
Fix 4: Therapy Reconsolidation -> Stage 5, Glitch 6, Q4
Fix 5: Corroboration + Source Questions -> Bridge 6, Glitch 2+4, Q1/Q7
"""

import sys
sys.path.append("src/core")
from types import Engram, ChemicalState, Adapter

# ──────────────────────────────────────────────
# Fix 1: Deep Encoding
# ──────────────────────────────────────────────

def deep_encoding(is_deep: bool = True) -> dict:
    """
    Fix Stage 2: Elaborative Encoding
    S7, S3 Stage 2, Adapter workbench-to-episode, Repo CogMem, Repairs Glitch 7 Shallow
    """
    if is_deep:
        return {
            "ca2": 70, "difficulty": 5.0, "stability": 1.2,
            "description": "Deep: Teach, connect, elaborate -> More co-firing -> More welding -> More routes",
            "effect": "Stability 1.2 (vs 0.6 shallow), Difficulty 5.0 (vs 7.5)",
            "examples": ["Teach it to someone", "Connect to prior knowledge", "Create vivid image", "Ask 'Why?'"],
        }
    else:
        return {
            "ca2": 40, "difficulty": 7.5, "stability": 0.6,
            "description": "Shallow: Re-read, highlight -> Small calcium, no weld",
            "effect": "Stability 0.6, Difficulty 7.5 — Feels fluent, but fragile",
        }

# ──────────────────────────────────────────────
# Fix 2: Sleep + Spacing + Testing
# ──────────────────────────────────────────────

def sleep_spacing(review_success: bool, slept: bool, spacing_days: int = 1) -> dict:
    """
    Fix Stage 4: Sleep + Spacing + Testing
    S7, S3 Stage 4, Adapter hippocampus-to-neocortex, Repo FSRS, Repairs Glitch 7
    """
    if review_success and slept:
        multiplier = 2.5
        desc = "Review + Sleep = Late LTP, Stability x2.5 — Best"
    elif review_success:
        multiplier = 1.2
        desc = "Review, No Sleep = Early LTP only, Stability x1.2"
    else:
        multiplier = 0.5
        desc = "Review Fail = Stability x0.5"
    # Spacing bonus: Longer spacing (up to 10 days) gives more benefit if success
    spacing_bonus = min(1.5, 1.0 + spacing_days * 0.05)
    total = multiplier * spacing_bonus if review_success else multiplier
    return {
        "multiplier": total,
        "spacing_bonus": spacing_bonus,
        "description": desc,
        "spacing_note": f"Spacing {spacing_days} days: Bonus x{spacing_bonus:.2f} — Spacing > Massing",
        "testing_note": "Testing (Retrieval) > Re-reading — Retrieval is reconsolidation with effort",
    }

# ──────────────────────────────────────────────
# Fix 3: Prospective / Implementation Intentions
# ──────────────────────────────────────────────

def prospective(cue_distinctiveness: float, vividness: float, dopamine: float) -> dict:
    """
    Fix Stage 1+5: Implementation Intentions
    S7, S3 Stage 1+5, Adapter intention-to-cue, Repo CogMem + FSRS, Repairs Q2 Fail
    Link = (Vividness * 0.5) + (Cue Distinctiveness * 0.3) + (Dopamine * 0.2)
    """
    link = (vividness * 0.5) + (cue_distinctiveness * 0.3) + (dopamine * 0.2)
    automaticity = min(90, link)
    monitoring_load = 100 - automaticity
    return {
        "link": link,
        "automaticity": automaticity,
        "monitoring_load": monitoring_load,
        "success": link > 60,
        "description": f"IF Cue THEN Action: Link {link:.1f} {'PASS' if link > 60 else 'FAIL'}",
        "formula": "Link = (Vividness*0.5) + (Cue Distinctiveness*0.3) + (Dopamine*0.2)",
        "example": "IF I touch door handle, THEN I grab keys from hook — Vividly imagine it",
    }

# ──────────────────────────────────────────────
# Fix 4: Therapy Reconsolidation
# ──────────────────────────────────────────────

def therapy(therapy_type: str = "emdr", sessions: int = 1, safety_adapter: Adapter = None) -> dict:
    """
    Fix Stage 5: EMDR / TF-CBT
    S7, S3 Stage 5, Adapter trigger-to-safety, Repo BeliefSim, Repairs Glitch 6, Q4
    EMDR: Faster (+0.02/trial in v3.2 FIXED, was +0.12 too fast)
    TF-CBT: Slower (+0.01/trial) + Source training
    """
    if safety_adapter is None:
        safety_adapter = Adapter(name="trigger-to-safety", quality=0.20, strength=0.30)
    # v3.2 FIXED gain: +0.02/trial, 5 trials/session for EMDR
    if therapy_type == "emdr":
        gain_per_session = 0.02 * 5  # 5 trials
        desc = "EMDR: Safe Reactivation + Bilateral Stimulation -> Train Safety Adapter fast"
    else:  # tf-cbt
        gain_per_session = 0.01 * 3  # 3 trials, slower but more explicit
        desc = "TF-CBT: Exposure + Restructuring -> Train Safety + Source Adapter slower"
    total_gain = gain_per_session * sessions
    new_quality = min(0.98, safety_adapter.quality + total_gain)
    return {
        "therapy_type": therapy_type,
        "sessions": sessions,
        "gain": total_gain,
        "old_quality": safety_adapter.quality,
        "new_quality": new_quality,
        "description": desc,
        "note": "Therapy does NOT erase fear. It trains safety to outcompete fear.",
        "sleep_note": "Sleep after therapy consolidates Safety adapter (x1.5 gain if slept)",
    }

# ──────────────────────────────────────────────
# Fix 5: Corroboration + Source Questions
# ──────────────────────────────────────────────

def corroboration(has_photo: bool = False, has_witness: bool = False, has_document: bool = False, source_question_asked: bool = False) -> dict:
    """
    Fix Bridge 6: Corroboration + Source Questions
    S7, S4 Bridge 6, Adapter pfc-to-source-tag, Repo MINERVA 2 + CogMem, Repairs Glitch 2+4, Q1/Q7
    """
    evidence_count = sum([has_photo, has_witness, has_document])
    # Each piece of evidence boosts Source Score by 15
    source_boost = evidence_count * 15
    if source_question_asked:
        source_boost += 10  # "Where did you see this?" boosts PFC
    return {
        "evidence_count": evidence_count,
        "source_boost": source_boost,
        "has_photo": has_photo,
        "has_witness": has_witness,
        "has_document": has_document,
        "source_question_asked": source_question_asked,
        "description": f"Corroboration: {evidence_count} pieces of evidence -> Source Score +{source_boost}",
        "source_questions": [
            "Where did you see this? Photo? Told? Imagined?",
            "Was it vivid or faint?",
            "Did someone tell you this, or did you see it yourself?",
        ],
        "effect": "Corroboration beats Vividness. Photo (High Quality) beats Suggestion (High Strength).",
    }

# --- Test ---
if __name__ == "__main__":
    print("=== Fixes Demo ===")
    print("\nFix 1: Deep Encoding")
    print(f"  {deep_encoding(is_deep=True)['description']}")
    print("\nFix 2: Sleep + Spacing + Testing")
    r2 = sleep_spacing(review_success=True, slept=True, spacing_days=3)
    print(f"  {r2['description']}, Total Multiplier={r2['multiplier']:.2f}")
    print("\nFix 3: Prospective")
    r3 = prospective(cue_distinctiveness=90, vividness=80, dopamine=60)
    print(f"  {r3['description']}, Automaticity={r3['automaticity']:.0f}, Monitoring Load={r3['monitoring_load']:.0f}")
    print("\nFix 4: Therapy EMDR (6 sessions)")
    r4 = therapy(therapy_type="emdr", sessions=6)
    print(f"  {r4['description']}")
    print(f"  Safety Q: {r4['old_quality']:.2f} -> {r4['new_quality']:.2f} (was 0.20 -> 0.80, realistic)")
    print("\nFix 4: Therapy TF-CBT (6 sessions)")
    r4b = therapy(therapy_type="tfcbt", sessions=6)
    print(f"  Safety Q: {r4b['old_quality']:.2f} -> {r4b['new_quality']:.2f} (slower, more explicit)")
    print("\nFix 5: Corroboration")
    r5 = corroboration(has_photo=True, has_witness=False, has_document=True, source_question_asked=True)
    print(f"  {r5['description']}")
    print(f"  Source Questions: {r5['source_questions'][0]}")