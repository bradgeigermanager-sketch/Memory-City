"""
quests/quest5_collective.py — Q5 Collective Delusion
Question: When was the explosion? Symbol says 10:25, Truth is 10:30.
Maps to: S3 Stage 5 At Scale, S2A Collective, S6 Glitch 3, T2
Adapter: q5_symbol-to-memory
Repo: Simulacra + OASIS + Misinformation Multi-Agent
"""

import sys
sys.path.append("src/integration")
from collective import Agent, collective_belief, conformity_update

class CollectiveQuest:
    def __init__(self, n_agents: int = 7, seed: int = 42):
        self.n_agents = n_agents
        self.seed = seed
        self.agents = []
        for i in range(n_agents):
            if i == 0:
                self.agents.append(Agent(agent_id=i, belief=0.90, confidence=0.90, susceptibility=0.2, adapter_quality=0.40))
            else:
                self.agents.append(Agent(agent_id=i, belief=0.50, confidence=0.50, susceptibility=0.70, adapter_quality=0.70))
        self.symbol = "Clock at 10:25"
        self.true_time = "10:30"
        self.turn = 0

    def turn_inject_symbol(self):
        print("=== TURN 0: Symbol Injection (God Mode, Simulacra) ===")
        print(f"  Symbol: '{self.symbol}' — Clock photo posted, goes viral")
        print(f"  True Time: {self.true_time} — But symbol is more vivid, more shareable")
        print(f"  → Symbol becomes Cue (Stage 5): Clock -> 'Explosion at 10:25'")
        print(f"  → Adapter: symbol-to-memory (To) — Symbol translates to Memory")
        print(f"  → Each share = Reconsolidation: Group re-welds around symbol")

    def turn_spread(self, turns: int = 5, intervention: str = None):
        print(f"\n=== TURNS 1-{turns}: Spread (Conformity Loop) ===")
        print(f"  Intervention: {intervention or 'None'}")
        for t in range(turns):
            self.turn += 1
            coll = collective_belief(self.agents)
            avg = sum(a.belief for a in self.agents) / len(self.agents)
            print(f"  Turn {self.turn}: Collective={coll:.2f}, Avg Individual={avg:.2f}")
            for agent in self.agents:
                if intervention == "corroboration":
                    agent.susceptibility = max(0.1, agent.susceptibility - 0.1)
                elif intervention == "source_question":
                    agent.susceptibility = max(0.1, agent.susceptibility - 0.15)
                conformity_update(agent, coll)

    def turn_confrontation(self):
        print("\n=== FINAL TURN: Confrontation ===")
        coll = collective_belief(self.agents)
        print(f"  Collective Belief in 10:25: {coll:.2f}")
        print(f"  True Accuracy: 0.0 (Explosion was at {self.true_time})")
        print(f"  Alignment = 100 - |{coll*100:.0f} - 0| = {100 - coll*100:.1f}")
        if coll < 0.5:
            print("  → Collective corrected. Symbol debunked.")
            return "WIN"
        elif coll < 0.7:
            print("  → Collective partially corrected. Some still believe 10:25.")
            return "DRAW"
        else:
            print("  → Collective Delusion Locked. Symbol > Truth.")
            print("  → S6 Glitch 3: Collective False Memory — Symbol becomes cue, group reconsolidates.")
            return "LOSE"

    def run(self, intervention: str = None, turns: int = 5):
        print("=== QUEST 5: COLLECTIVE DELUSION ===")
        print(f"Question: When was the explosion? Symbol says 10:25, Truth is 10:30.")
        self.turn_inject_symbol()
        self.turn_spread(turns=turns, intervention=intervention)
        result = self.turn_confrontation()
        print(f"\n=== Q5 VERDICT: {result} ===")
        if result == "WIN":
            print("Lesson: Corroboration + Source Questions break conformity loop.")
        else:
            print("Lesson: Confidence (Social) ≠ Accuracy. Collective can be confidently wrong.")
        return result

if __name__ == "__main__":
    print("--- Path A: No Intervention ---")
    q5_a = CollectiveQuest(n_agents=7, seed=42)
    q5_a.run(intervention=None, turns=5)
    print("\n" + "="*72 + "\n")
    print("--- Path B: Corroboration Intervention ---")
    q5_b = CollectiveQuest(n_agents=7, seed=42)
    q5_b.run(intervention="corroboration", turns=5)