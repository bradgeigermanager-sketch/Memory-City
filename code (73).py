"""
engine/dashboard.py — Two-City Dashboard
Shows Chemical (left) + Conceptual (right) + Translation (middle) in real time.
Maps to: S1 + S2 + S8
"""

def render_dashboard(engine, title: str = "MEMORY CITY"):
    """Render dashboard from UnifiedMemoryEngine state."""
    state = engine.get_state()
    fsrs = state["fsrs"]
    minerva = state["minerva"]
    adapter = state["adapter"]

    def bar(value: float, max_val: float = 1.0, width: int = 20) -> str:
        filled = int((value / max_val) * width)
        filled = max(0, min(width, filled))
        return "█" * filled + "░" * (width - filled)

    def bar_100(value: float, width: int = 20) -> str:
        return bar(value, 100.0, width)

    print(f"\n{'='*72}")
    print(f"  {title}  |  Fact: {state['fact'][:50]}")
    print(f"{'='*72}")
    print(f"  CHEMICAL CITY (S1)                    |  CONCEPTUAL CITY (S2)")
    print(f"  ──────────────────────────────────      |  ──────────────────────────────────")
    print(f"  Stability (LTP): {fsrs['stability']:>5.1f} days {bar(fsrs['stability'], 40)}  |  Belief: {state['belief']:>4.2f} {bar(state['belief'])}")
    print(f"  Retention (Accuracy): {fsrs['retention']:.2f} {bar(fsrs['retention'])}  |  Confidence: {state['belief']:>4.2f} (from Belief)")
    print(f"  Difficulty: {fsrs['difficulty']:>5.1f} /10          |  Alignment: {state['alignment']:>5.1f} /100")
    print(f"  Is False Trace? {str(fsrs['is_false']):>5}              |  Echo (Vividness): {minerva['echo']:.2f} {bar(minerva['echo'])}")
    print(f"  PFC: {state['pfc']:>5.1f} {bar_100(state['pfc'])}  |  Familiarity: {minerva['familiarity']:.2f} {bar(minerva['familiarity'])}")
    print(f"  Cortisol: {state['cortisol']:>5.1f} {bar_100(state['cortisol'])}  |  Accuracy (True): {minerva['accuracy']:.2f} {bar(minerva['accuracy'])}")
    print(f"  ──────────────────────────────────      |  ──────────────────────────────────")
    print(f"  TRANSLATION LAYER (S8) — Bridge 6: pfc-to-source-tag")
    print(f"  Adapter Quality: {adapter['quality']:.2f} {bar(adapter['quality'])}  |  Strength: {adapter['strength']:.2f} {bar(adapter['strength'])}")
    print(f"  Quality = Correctness | Strength = Influence | Danger = Low Q + High S")
    print(f"  Round-Trip Fidelity: {adapter['quality'] * adapter['quality']:.2f} | False Memory Risk: {1 - adapter['quality']**2:.2f}")
    print(f"{'='*72}")

    if fsrs['retention'] < 0.6 and state['belief'] > 0.7:
        print("  ⚠ DANGER ZONE: Weak Trace + High Confidence = False Memory Risk!")
        print("  → Fix: Corroboration + Source Check + Sleep (T2)")
    elif state['alignment'] > 80:
        print("  ✓ ALIGNED: Chemical ≈ Conceptual — Trusted Memory")
    elif state['alignment'] > 60:
        print("  ~ PARTIAL: Check source, sleep, corroborate")
    else:
        print("  ✗ MISALIGNED: Confidence ≠ Accuracy — Do NOT trust this memory yet")

if __name__ == "__main__":
    import sys
    sys.path.append("src/integration")
    from unified_engine import UnifiedMemoryEngine
    print("--- Maya (FSRS, Aligned) ---")
    maya = UnifiedMemoryEngine(fact="Hippocampus = Index", pfc=85)
    maya.encode(is_deep=True, dopamine=60, day=0)
    maya.review(success=True, slept=True, day=1)
    render_dashboard(maya, "MAYA — Q3")
    print("\n--- Leo (Cram, Misaligned) ---")
    leo = UnifiedMemoryEngine(fact="Hippocampus = Index", pfc=40, cortisol=85)
    leo.encode(is_deep=False, dopamine=30, day=0)
    leo.suggest("Hippocampus = Warehouse", strength=0.85)
    render_dashboard(leo, "LEO — Q3 + False Memory")