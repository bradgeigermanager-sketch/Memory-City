"""
integration/collective.py — S2 Collective Memory
Game Proxy: Toy numeric model for Simulacra (7 agents) + OASIS (1M agents).
Real Simulacra / OASIS: LLM agents with prompts, memory, actions. See connectors.py.
"""

from dataclasses import dataclass
from typing import List
import random

@dataclass
class Agent:
    agent_id: int
    belief: float
    confidence: float
    susceptibility: float
    adapter_quality: float

def collective_belief(agents: List[Agent]) -> float:
    """Collective Belief = Weighted average by Confidence (not Accuracy — that's the problem)."""
    if not agents:
        return 0.0
    total_weight = sum(a.confidence for a in agents)
    if total_weight == 0:
        return 0.0
    return sum(a.belief * a.confidence for a in agents) / total_weight

def conformity_update(agent: Agent, collective: float, god_mode_injection: str = None) -> Agent:
    """Conformity: Individual Belief moves toward Collective Belief."""
    if god_mode_injection:
        collective = 0.90  # Injected belief is strong
    shift = (collective - agent.belief) * agent.susceptibility * 0.3
    agent.belief = max(0.0, min(1.0, agent.belief + shift))
    agent.confidence = min(0.98, agent.confidence + 0.05)
    return agent

def simulate_collective(n_agents: int = 7, n_turns: int = 5, god_mode: bool = False, seed: int = 42) -> List[Agent]:
    """Simulate Q5 Collective Delusion at town scale (Simulacra). For OASIS scale, n_agents=1_000_000."""
    random.seed(seed)
    agents = []
    for i in range(n_agents):
        if i == 0:
            agents.append(Agent(agent_id=i, belief=0.90, confidence=0.90, susceptibility=0.2, adapter_quality=0.40))
        else:
            agents.append(Agent(agent_id=i, belief=0.50, confidence=0.50, susceptibility=0.70, adapter_quality=0.70))
    print(f"=== Collective Simulation: {n_agents} agents, {n_turns} turns, God Mode={god_mode} ===")
    for turn in range(n_turns):
        coll = collective_belief(agents)
        avg = sum(a.belief for a in agents) / len(agents)
        print(f"  Turn {turn}: Collective={coll:.2f}, Avg Individual={avg:.2f}")
        for agent in agents:
            conformity_update(agent, coll, god_mode_injection="Clock says 10:25, explosion!" if god_mode and turn == 1 else None)
    final = collective_belief(agents)
    print(f"  Final Collective: {final:.2f} (True Accuracy: 0.0 — Collective is WRONG but CONFIDENT)")
    return agents

if __name__ == "__main__":
    print("--- Q5 Without God Mode ---")
    simulate_collective(n_agents=7, n_turns=5, god_mode=False)
    print("\n--- Q5 With God Mode Injection ---")
    simulate_collective(n_agents=7, n_turns=5, god_mode=True)