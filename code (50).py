"""
integration/connectors.py — S9 Repo → Component Registry
Game Proxy: Registry is descriptive, not code. It maps repos to components.
Real Repo API: See repo_url for clone + real API.

This is the single source of truth for cross-referencing.
If you add a repo, add it here. If you change a repo, change it here.
"""

from dataclasses import dataclass
from typing import Dict, List

@dataclass
class RepoConnector:
    repo_name: str
    repo_url: str
    systems: List[str]
    stages: List[str]
    bridges: List[str]
    loops: List[str]
    quests: List[str]
    tech: List[str]
    adapters: List[str]
    output_type: str
    input_type: str
    converts_to: str
    is_game_proxy: bool = True  # True = Game abstraction, False = Real Repo API
    real_api_note: str = ""

REPO_REGISTRY: Dict[str, RepoConnector] = {
    "py-fsrs": RepoConnector(
        repo_name="py-fsrs",
        repo_url="https://github.com/open-spaced-repetition/py-fsrs",
        systems=["S1 Chemical", "S3 Stages"],
        stages=["Stage 4 Transfer"],
        bridges=["Bridge 2 Consolidation"],
        loops=["Loop 1 Dopamine"],
        quests=["Q3 Exam"],
        tech=["T1 Hippocampus Index", "T5 Striatum Casino"],
        adapters=["hippocampus-to-neocortex"],
        output_type="Stability (days), Retention (0-1), Difficulty (1-10)",
        input_type="Echo Strength (0-1) for MINERVA 2",
        converts_to="MINERVA 2 Echo",
        is_game_proxy=False,
        real_api_note="Real API: Scheduler().review_card(card, Rating.Good) -> (new_card, log). Card has stability, difficulty, due, state. NOT fact/confidence.",
    ),
    "fsrs-rs": RepoConnector(
        repo_name="fsrs-rs",
        repo_url="https://github.com/open-spaced-repetition/fsrs-rs",
        systems=["S1 Chemical", "S3 Stages"],
        stages=["Stage 4 Transfer"],
        bridges=["Bridge 2"],
        loops=["Loop 1"],
        quests=["Q3 Exam (1000 Sims)"],
        tech=["T1", "T5"],
        adapters=["hippocampus-to-neocortex"],
        output_type="Stability, Retention (fast, Rust)",
        input_type="Echo Strength",
        converts_to="MINERVA 2 Echo",
        is_game_proxy=False,
        real_api_note="Real API: Rust crate. For Python, use fsrs-rs-python. For 1M Sims, use Rust, not Python loop.",
    ),
    "fsrs-optimizer": RepoConnector(
        repo_name="fsrs-optimizer",
        repo_url="https://github.com/open-spaced-repetition/fsrs-optimizer",
        systems=["S1", "S3 Stage 4"],
        stages=["Stage 4 Transfer (Personalized)"],
        bridges=["Bridge 2"],
        loops=["Loop 1"],
        quests=["Q3"],
        tech=["T1"],
        adapters=["hippocampus-to-neocortex"],
        output_type="Optimized Stability/Difficulty weights (17-21 params)",
        input_type="FSRS Scheduler weights",
        converts_to="py-fsrs Scheduler",
        is_game_proxy=False,
        real_api_note="Real API: Takes ReviewLog list, returns optimized w weights. Not game formula.",
    ),
    "minerva2": RepoConnector(
        repo_name="JNickReidPsyc/False-memory-simulations (MINERVA 2)",
        repo_url="https://github.com/JNickReidPsyc/False-memory-simulations",
        systems=["S1", "S2", "S3 Stage 5"],
        stages=["Stage 5 Reassembly"],
        bridges=["Bridge 3 Retrieval", "Bridge 6 Source"],
        loops=["Loop 4 Source"],
        quests=["Q1 Birthday", "Q6 Aging", "Q7 Child Witness"],
        tech=["T2 Prefrontal Inspector"],
        adapters=["cue-to-memory", "pfc-to-source-tag"],
        output_type="Echo Strength (Vividness), Familiarity",
        input_type="Belief (0-1) for BeliefSim",
        converts_to="BeliefSim Belief",
        is_game_proxy=True,
        real_api_note="Game Proxy: Real repo is DRM simulation scripts, not a library. Our Engram.echo_strength is proxy for real MINERVA 2 Echo = sum(similarity^3 * trace).",
    ),
    "cogmem": RepoConnector(
        repo_name="nicolastorresr/CogMem",
        repo_url="https://github.com/nicolastorresr/CogMem",
        systems=["S1", "S2", "S3 Stage 1-2"],
        stages=["Stage 1 Intake", "Stage 2 Workbench"],
        bridges=["Bridge 1 Encoding", "Bridge 6 Source"],
        loops=["Loop 4 Source"],
        quests=["Q2 Keys", "Q6 Aging"],
        tech=["T2", "T4"],
        adapters=["workbench-to-episode", "pfc-to-source-tag"],
        output_type="Working Memory content, PFC Load, Binding Errors",
        input_type="Trace vectors for MINERVA 2",
        converts_to="MINERVA 2 Trace",
        is_game_proxy=True,
        real_api_note="Game Proxy: Real CogMem is full cognitive architecture (perception, WM, LTM, consciousness). Our Workbench is simplified snapshot.",
    ),
    "beliefsim": RepoConnector(
        repo_name="MichiganNLP/belief-sim",
        repo_url="https://github.com/MichiganNLP/belief-sim",
        systems=["S2 Conceptual"],
        stages=["Stage 1 Filter", "Stage 5 Retrieval Bias"],
        bridges=["Bridge 1", "Bridge 6"],
        loops=["Loop 2 Stress", "Loop 3 Emotion"],
        quests=["Q1", "Q4 Trauma", "Q7", "Q8 Deepfake"],
        tech=["T3 Amygdala Tagger"],
        adapters=["schema-to-chem", "event-to-tag"],
        output_type="Belief (0-1), Susceptibility, Schema Weight",
        input_type="Attention Bias for CogMem",
        converts_to="CogMem Attention",
        is_game_proxy=True,
        real_api_note="Game Proxy: Real BeliefSim is prompt-conditioned LLM simulation (text in, text out). Our Belief float is parsed from text via beliefsim_text_to_float().",
    ),
    "misinformation-multiagent": RepoConnector(
        repo_name="perry-C/misinformation_intervention_multiagent",
        repo_url="https://github.com/perry-C/misinformation_intervention_multiagent",
        systems=["S2", "S3 Stage 5"],
        stages=["Stage 5 Reconsolidation (Social)"],
        bridges=["Bridge 3", "Bridge 6"],
        loops=["Loop 4"],
        quests=["Q1", "Q5 Collective"],
        tech=["T2"],
        adapters=["suggestion-to-imagination"],
        output_type="Intervention Effect (Corroboration works? 0-1)",
        input_type="Collective Belief for Simulacra",
        converts_to="Simulacra Collective Belief",
        is_game_proxy=True,
        real_api_note="Game Proxy: Real repo is dissertation code for misinformation intervention. Our collective.py is toy numeric model.",
    ),
    "simulacra": RepoConnector(
        repo_name="koutroutsios172/simulacra",
        repo_url="https://github.com/koutroutsios172/simulacra",
        systems=["S2 Collective"],
        stages=["Stage 5 At Scale"],
        bridges=[],
        loops=["Loop 4"],
        quests=["Q5", "Q8"],
        tech=["T2"],
        adapters=["symbol-to-memory"],
        output_type="Misinfo Spread Graph, Collective Belief",
        input_type="Collective Belief for OASIS",
        converts_to="OASIS Collective Belief",
        is_game_proxy=True,
        real_api_note="Game Proxy: Real Simulacra agents are LLM agents (prompts, memory, actions). Our Agent(belief, confidence) is toy numeric agent.",
    ),
    "oasis": RepoConnector(
        repo_name="camel-ai/oasis",
        repo_url="https://github.com/camel-ai/oasis",
        systems=["S2 Collective"],
        stages=["Stage 5 At Scale (1M)"],
        bridges=[],
        loops=["Loop 4"],
        quests=["Q5"],
        tech=[],
        adapters=["symbol-to-memory"],
        output_type="Misinformation Spread (1M agents)",
        input_type="Collective Belief",
        converts_to="BeliefSim Belief (Aggregate)",
        is_game_proxy=True,
        real_api_note="Game Proxy: Real OASIS is 1M LLM agents. Our collective.py is 7-agent toy model with same logic.",
    ),
    "transformers": RepoConnector(
        repo_name="huggingface/transformers",
        repo_url="https://github.com/huggingface/transformers",
        systems=["S8 Translation"],
        stages=["All Stages (Base Model)"],
        bridges=["All Bridges (Base)"],
        loops=[],
        quests=["All (Base)"],
        tech=["All (Base)"],
        adapters=["Base Model (Frozen)"],
        output_type="Logits / Hidden States",
        input_type="Adapter Input (Hidden States)",
        converts_to="PEFT Adapter Input",
        is_game_proxy=False,
        real_api_note="Real API: AutoModelForSeq2SeqLM.from_pretrained('facebook/nllb-200-distilled-600M'), model.generate().",
    ),
    "peft": RepoConnector(
        repo_name="huggingface/peft",
        repo_url="https://github.com/huggingface/peft",
        systems=["S8 Translation"],
        stages=["All Stages (Adapter Training)"],
        bridges=["All Bridges (Adapter)"],
        loops=[],
        quests=["All (Adapter)"],
        tech=["All (Adapter)"],
        adapters=["LoRA per Bridge"],
        output_type="LoRA Weights (1-5% params)",
        input_type="Adapter Weights for PEFT",
        converts_to="PEFT Adapter",
        is_game_proxy=False,
        real_api_note="Real API: LoraConfig(r=16, lora_alpha=32, target_modules=[...]), get_peft_model(model, config). Strength = lora_alpha / r.",
    ),
    "adapter-transformers": RepoConnector(
        repo_name="adapter-hub/adapter-transformers",
        repo_url="https://github.com/adapter-hub/adapter-transformers",
        systems=["S8 Translation"],
        stages=["All Stages (Adapter Loading)"],
        bridges=["All Bridges (Adapter Loading)"],
        loops=[],
        quests=["All"],
        tech=["All"],
        adapters=["AdapterHub Adapters"],
        output_type="Loaded Adapter",
        input_type="Translation Output",
        converts_to="Conceptual / Chemical Text",
        is_game_proxy=False,
        real_api_note="Real API: AutoModelWithHeads, model.load_adapter('sentiment/sst-2@ukp'). DIFFERENT from PEFT. Do not mix.",
    ),
}

def get_connector(repo_name: str) -> RepoConnector:
    return REPO_REGISTRY[repo_name]

def list_repos_for_stage(stage: str) -> list[str]:
    return [r for r, c in REPO_REGISTRY.items() if stage in c.stages]

def list_repos_for_quest(quest: str) -> list[str]:
    return [r for r, c in REPO_REGISTRY.items() if quest in c.quests]

def list_repos_for_adapter(adapter: str) -> list[str]:
    return [r for r, c in REPO_REGISTRY.items() if adapter in c.adapters]

if __name__ == "__main__":
    print("=== Repos for Stage 4 Transfer ===")
    for r in list_repos_for_stage("Stage 4 Transfer"):
        c = REPO_REGISTRY[r]
        print(f"  - {r}: {c.repo_url}")
        print(f"    Proxy? {c.is_game_proxy}, Real API: {c.real_api_note[:80]}...")
    print("\n=== Repos for Q1 Birthday ===")
    for r in list_repos_for_quest("Q1 Birthday"):
        print(f"  - {r} -> {REPO_REGISTRY[r].converts_to}")
    print("\n=== Repos for Adapter pfc-to-source-tag ===")
    for r in list_repos_for_adapter("pfc-to-source-tag"):
        print(f"  - {r}")