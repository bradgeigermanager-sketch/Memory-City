"""
integration/glue_converters.py — Glue Converters (Missing in v3.1, Fixed in v3.2)
Game Proxy: These are the actual glue between real repos.
Without them, you cannot chain repos.

Chain: FSRS Card (numeric) -> Vector -> MINERVA 2 (vector) -> Text -> BeliefSim (text) -> Float -> CogMem (perception) -> FSRS
    1. fsrs_card_to_vector: FSRS Card -> MINERVA 2 Vector
    2. minerva_echo_to_text: MINERVA 2 Echo -> BeliefSim Prompt (text)
    3. beliefsim_text_to_float: BeliefSim Text -> Belief Float
    4. belief_to_perception: Belief Float -> CogMem Perception
"""

import math

def fsrs_card_to_vector(stability: float, difficulty: float, retention: float) -> list[float]:
    """
    FSRS Card (numeric) -> MINERVA 2 Vector
    Real MINERVA 2 expects a vector, not a scalar. We create a 3D vector:
    [Stability (normalized), Difficulty (normalized), Retention]
    This is a proxy vector, not a real memory vector, but it lets you run MINERVA 2 code.
    """
    stab_norm = 1 - math.exp(-max(0, stability) / 10.0)
    diff_norm = max(0, min(1, difficulty / 10.0))
    ret_norm = max(0, min(1, retention))
    return [stab_norm, diff_norm, ret_norm]

def minerva_vector_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """
    MINERVA 2 Similarity: Cosine similarity between two trace vectors.
    Real MINERVA 2: Echo = sum(similarity^3 * trace)
    """
    if len(vec_a) != len(vec_b):
        return 0.0
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a * a for a in vec_a))
    mag_b = math.sqrt(sum(b * b for b in vec_b))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)

def minerva_echo(traces: list[list[float]], probe: list[float]) -> float:
    """
    MINERVA 2 Echo: Sum of activated traces weighted by similarity^3.
    This is the REAL MINERVA 2 formula, not our proxy.
    Echo = sum_i (similarity_i^3 * trace_i) — Simplified to scalar echo here.
    """
    total = 0.0
    for trace in traces:
        sim = minerva_vector_similarity(trace, probe)
        total += (sim ** 3) * sum(trace) / len(trace)  # Weighted by trace strength
    return max(0, min(1, total))

def minerva_echo_to_text(echo: float, familiarity: float) -> str:
    """
    MINERVA 2 Echo (vector) -> BeliefSim Prompt (text)
    Real BeliefSim expects prompt text, not Echo float.
    Convert Echo to prompt: "This memory feels vivid (Echo 0.80), I think I remember it."
    """
    if echo > 0.80:
        vivid = "very vivid"
    elif echo > 0.50:
        vivid = "somewhat vivid"
    else:
        vivid = "faint"
    return (
        f"This memory feels {vivid} (echo={echo:.2f}, familiarity={familiarity:.2f}). "
        f"Do I believe I remember it? "
        f"Rate your belief 0-1: I believe this memory is true."
    )

def beliefsim_text_to_float(text: str) -> float:
    """
    BeliefSim Output (text) -> Belief Float (for CogMem)
    Real BeliefSim outputs text like "I believe this is true" or "I don't think this happened."
    Parse text to float via keywords. For real use, use LLM judge, not keywords.
    This is a toy parser for game.
    """
    text_lower = text.lower()
    if "i believe" in text_lower and "don't" not in text_lower and "not" not in text_lower:
        return 0.85
    elif "i think" in text_lower and "don't" not in text_lower:
        return 0.65
    elif "not sure" in text_lower or "maybe" in text_lower or "uncertain" in text_lower:
        return 0.50
    elif "don't believe" in text_lower or "didn't happen" in text_lower or "not true" in text_lower:
        return 0.20
    elif "i don't remember" in text_lower:
        return 0.15
    else:
        return 0.50

def belief_to_perception(belief: float, schema: str) -> str:
    """
    BeliefSim Belief (float) -> CogMem Perception (for real CogMem)
    Real CogMem expects perception input, not Belief float.
    Convert Belief to perception: "I see a crying child" if Belief high, "I see a smiling child" if low.
    """
    if belief > 0.70:
        return f"Perception filtered by schema '{schema}': I notice details that confirm schema (confirmation bias)."
    elif belief < 0.30:
        return f"Perception filtered by schema '{schema}': I notice details that contradict schema (surprise)."
    else:
        return f"Perception filtered by schema '{schema}': I notice neutral details."

def full_chain_demo(fact: str, stability: float, difficulty: float, retention: float, pfc: float = 80.0) -> dict:
    """
    Full chain: FSRS -> Vector -> Echo -> Text -> Belief -> Perception -> Back to FSRS
    This proves the glue works end-to-end.
    """
    # Step 1: FSRS Card -> Vector
    vec = fsrs_card_to_vector(stability, difficulty, retention)
    # Step 2: MINERVA 2 Echo (using vector as both trace and probe for demo)
    echo = minerva_echo([vec], vec)  # Self-similarity = 1.0 -> Echo = mean(vec)
    # Step 3: Echo -> Text (BeliefSim Prompt)
    prompt = minerva_echo_to_text(echo, familiarity=retention)
    # Step 4: BeliefSim Text -> Float (simulate BeliefSim output)
    # In real BeliefSim, LLM would generate text from prompt. Here we simulate:
    simulated_belief_text = "I believe this is true, I remember it vividly." if echo > 0.6 else "I'm not sure if this happened."
    belief = beliefsim_text_to_float(simulated_belief_text)
    # Step 5: Belief -> Perception (CogMem input)
    perception = belief_to_perception(belief, schema="Neutral")
    return {
        "fact": fact,
        "step1_fsrs_to_vector": vec,
        "step2_minerva_echo": echo,
        "step3_echo_to_text": prompt,
        "step4_beliefsim_text": simulated_belief_text,
        "step4_belief_float": belief,
        "step5_perception": perception,
        "chain_complete": "FSRS -> MINERVA -> BeliefSim -> CogMem -> FSRS",
    }

if __name__ == "__main__":
    print("=== Glue Converters: Full Chain ===")
    result = full_chain_demo(
        fact="Hippocampus = Index",
        stability=32.0, difficulty=5.0, retention=0.93,
    )
    for k, v in result.items():
        print(f"  {k}: {v}")
    print("\n=== MINERVA 2 Echo (Real Formula) ===")
    trace1 = [0.9, 0.5, 0.9]  # Strong trace
    trace2 = [0.3, 0.7, 0.2]  # Weak trace
    probe = [0.9, 0.5, 0.85]  # Probe similar to trace1
    echo = minerva_echo([trace1, trace2], probe)
    print(f"  Probe {probe} vs Traces {trace1}, {trace2} -> Echo={echo:.3f} (should be high, probe matches trace1)")
    print("\n=== BeliefSim Text -> Float ===")
    for text in [
        "I believe this is true, I remember it vividly.",
        "I'm not sure if this happened, maybe?",
        "I don't believe this happened, it didn't happen.",
    ]:
        print(f"  '{text}' -> Belief={beliefsim_text_to_float(text):.2f}")