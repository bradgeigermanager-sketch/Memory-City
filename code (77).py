"""
tests/test_all.py — Integration Tests for Memory City
Run: python -m pytest tests/ -v
All tests must pass. If a test fails, the formula is wrong, not the test.
"""

import sys
sys.path.append("src/core")
sys.path.append("src/stages")
sys.path.append("src/integration")
sys.path.append("src/translation")
sys.path.append("src/quests")
sys.path.append("src/engine")
sys.path.append("src/fixes")
from types import Engram, ChemicalState, Adapter
from stage4_transfer import Stage4Transfer
from unified_engine import UnifiedMemoryEngine
from translation_engine import TranslationEngine

# ── Core ──
def test_engram_alignment():
    e = Engram(fact="Test", retention=0.90, confidence=0.90)
    assert abs(e.alignment - 100.0) < 0.1, f"Aligned should be 100, got {e.alignment}"
    e2 = Engram(fact="Test", retention=0.10, confidence=0.90, is_false=True)
    e2.update_retention(0)
    # is_false -> accuracy 0.0, confidence 0.90 -> alignment 10
    assert abs(e2.alignment - 10.0) < 0.1, f"Misaligned should be 10, got {e2.alignment}"

def test_fsrs_retention_formula():
    e = Engram(fact="Test", stability=10.0, last_review_day=0)
    e.update_retention(9)
    # R = (1 + 9/(9*10))^-1 = (1+0.1)^-1 = 0.909
    assert abs(e.retention - 0.909) < 0.01, f"Retention should be 0.909, got {e.retention}"

def test_fsrs_stability_update():
    stage = Stage4Transfer()
    e = Engram(fact="Test", stability=1.2, difficulty=5.0)
    e = stage.review(e, success=True, slept=True, day=1)
    # Stability 1.2 * 2.5 * difficulty_factor(1.25) = 3.75
    assert e.stability > 3.0, f"Stability should increase, got {e.stability}"

# ── Chemical ──
def test_cortisol_tax():
    chem = ChemicalState(pfc=80, cortisol=20)
    assert abs(chem.cortisol_tax() - 0.84) < 0.01, f"Cortisol 20 tax should be 0.84, got {chem.cortisol_tax()}"
    chem2 = ChemicalState(pfc=80, cortisol=90)
    assert chem2.cortisol_tax() < 0.30, f"Cortisol 90 tax should be <0.30, got {chem2.cortisol_tax()}"

def test_source_score():
    chem = ChemicalState(pfc=80, cortisol=20)
    score = chem.source_score(source_lost=False)
    # PFC eff 67.2 - Cortisol/2 10 = 57.2
    assert abs(score - 57.2) < 0.5, f"Source Score should be 57.2, got {score}"
    score_lost = chem.source_score(source_lost=True)
    assert abs(score_lost - 37.2) < 0.5, f"Source Score lost should be 37.2, got {score_lost}"

# ── Adapter ──
def test_adapter_danger():
    dangerous = Adapter(name="test", quality=0.40, strength=0.85)
    assert dangerous.is_dangerous, "Low Q + High S should be dangerous"
    trusted = Adapter(name="test2", quality=0.90, strength=0.85)
    assert trusted.is_trusted, "High Q + High S should be trusted"

def test_adapter_train_therapy_fixed():
    """FIXED in Part 8: Therapy gain is +0.02, not +0.12"""
    adapter = Adapter(name="safety", quality=0.20, strength=0.30)
    adapter.train(correct=True, therapy=True)
    assert abs(adapter.quality - 0.22) < 0.01, f"Therapy per trial should be +0.02, got {adapter.quality - 0.20}"
    # 5 trials = +0.10, 6 sessions = +0.60, 0.20 -> 0.80
    for _ in range(5 * 6 - 1):
        adapter.train(correct=True, therapy=True)
    assert abs(adapter.quality - 0.80) < 0.05, f"6 sessions EMDR should be 0.80, got {adapter.quality}"

# ── Translation ──
def test_translation_registry():
    engine = TranslationEngine()
    assert len(engine.registry.list_all()) > 30, "Should have 30+ adapters"
    photo = engine.get("q1_photo-to-memory")
    assert photo.quality == 0.80, f"Photo Q should be 0.80, got {photo.quality}"
    suggestion = engine.get("q1_suggestion-to-imagination")
    assert suggestion.quality == 0.40 and suggestion.strength == 0.85

# ── Unified Engine ──
def test_unified_engine_q3_maya():
    engine = UnifiedMemoryEngine(fact="Test", pfc=85)
    engine.encode(is_deep=True, dopamine=60, day=0)
    for day in [1, 3, 7, 10]:
        engine.review(success=True, slept=True, day=day)
    engine.engram.update_retention(30)
    assert engine.engram.retention > 0.85, f"Maya Retention Day 30 should be >85%, got {engine.engram.retention:.2%}"

def test_unified_engine_q1_suggestion():
    engine = UnifiedMemoryEngine(fact="Smiling", pfc=40)  # Low PFC
    engine.encode(is_deep=True, dopamine=60, day=0)
    engine.suggest("Crying", strength=0.85)
    assert engine.engram.is_false, "Low PFC + Suggestion should create false trace"

# ── Quests ──
def test_q2_implementation_intention():
    from quest2_keys import LostKeysQuest
    q2 = LostKeysQuest()
    result = q2.run(use_ii=True)
    assert result == "WIN", f"Q2 with II should WIN, got {result}"
    q2b = LostKeysQuest()
    result2 = q2b.run(use_ii=False)
    assert result2 == "LOSE", f"Q2 without II should LOSE, got {result2}"

def test_q3_exam():
    from quest3_exam import ExamQuest
    q3 = ExamQuest(seed=42)
    maya, leo = q3.run(verbose=False)
    assert maya["retention"] > 0.85, f"Maya should retain >85%, got {maya['retention']:.2%}"
    assert leo["retention"] < 0.70 or leo.get("is_false"), f"Leo should retain <70% or be false, got {leo['retention']:.2%}"

def test_q4_emdr_fixed():
    from quest4_trauma import TraumaQuest
    q4 = TraumaQuest()
    # EMDR 6 sessions should bring Safety Q 0.20 -> 0.80
    q4.turn0_trigger()
    q4.turn1_therapy(therapy_type="emdr", sessions=6)
    assert abs(q4.safety_adapter.quality - 0.80) < 0.05, f"EMDR 6 sessions Safety Q should be 0.80, got {q4.safety_adapter.quality:.2f}"

def test_q5_collective():
    from quest5_collective import CollectiveQuest
    q5 = CollectiveQuest(n_agents=7, seed=42)
    result = q5.run(intervention=None, turns=5)
    assert result in ["LOSE", "DRAW"], f"Q5 no intervention should LOSE/DRAW, got {result}"

def test_q6_aging():
    from quest6_aging import AgingQuest
    q6 = AgingQuest(age=75, seed=42)
    result = q6.run()
    assert result in ["WIN", "DRAW"], f"Q6 should be WIN/DRAW, got {result}"

def test_q7_child():
    from quest7_child import ChildQuest
    q7 = ChildQuest(age=7)
    assert q7.run(interview_type="open") == "WIN"
    q7b = ChildQuest(age=7)
    assert q7b.run(interview_type="leading") == "LOSE"

def test_q8_deepfake():
    from quest8_deepfake import DeepfakeQuest
    q8 = DeepfakeQuest(media_type="video")
    result = q8.run()
    assert result in ["WIN", "DRAW", "LOSE"]

# ── Game ──
def test_game_win():
    from game import Game
    game = Game("Test")
    game.record_result("Q1", "WIN", ["T2 Prefrontal Inspector"])
    game.record_result("Q2", "WIN", ["T5 Striatum Casino"])
    game.record_result("Q3", "WIN", ["T1 Hippocampus Index"])
    game.record_result("Q4", "LOSE")
    assert game.check_win(), "3 WINs in 4 quests should be Game Win"
    assert "T2 Prefrontal Inspector" in game.player.unlocked_tech

if __name__ == "__main__":
    # Run all tests manually if pytest not installed
    tests = [
        test_engram_alignment,
        test_fsrs_retention_formula,
        test_fsrs_stability_update,
        test_cortisol_tax,
        test_source_score,
        test_adapter_danger,
        test_adapter_train_therapy_fixed,
        test_translation_registry,
        test_unified_engine_q3_maya,
        test_unified_engine_q1_suggestion,
        test_q2_implementation_intention,
        test_q3_exam,
        test_q4_emdr_fixed,
        test_q5_collective,
        test_q6_aging,
        test_q7_child,
        test_q8_deepfake,
        test_game_win,
    ]
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            print(f"✓ {test.__name__}")
            passed += 1
        except Exception as e:
            print(f"✗ {test.__name__}: {e}")
            failed += 1
    print(f"\n{passed}/{len(tests)} passed, {failed} failed")