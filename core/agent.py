# core/agent.py
from rich.console import Console
from environments.physics_env import PhysicsWorld
from core.causal_graph import CausalGraph
from core.symbolic_engine import SymbolicEngine
from core.world_model import SimpleWorldModel
from core.logic_solver import LogicSolver
import torch
import matplotlib.pyplot as plt
import json
import os
from datetime import datetime

console = Console()

class NovaReasonerAgent:
    def __init__(self):
        self.env = PhysicsWorld()
        self.causal = CausalGraph()
        self.symbolic = SymbolicEngine()
        self.world_model = SimpleWorldModel()
        self.logic = LogicSolver()
        
        self.world_model.load()
        self.history = []
        self.stats_file = "performance_stats.json"
        self.load_stats()
        
        self.causal.add_causal_link("gravity", "fall")
        self.causal.add_causal_link("support", "stability")
    
    def load_stats(self):
        if os.path.exists(self.stats_file):
            with open(self.stats_file, 'r') as f:
                self.history = json.load(f)
    
    def save_stats(self, avg_loss, success, episodes):
        entry = {"timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                 "avg_loss": round(avg_loss, 4), "success": success, "episodes": episodes}
        self.history.append(entry)
        with open(self.stats_file, 'w') as f:
            json.dump(self.history[-100:], f, indent=2)
    
    def print_final_report(self):
        console.rule("[bold magenta]🚀 NovaReasoner v2.6 Final Multi-Agent Report[/bold magenta]")
        if self.history:
            recent = self.history[-5:]
            avg = sum(h["avg_loss"] for h in recent) / len(recent)
            success_rate = sum(1 for h in recent if h["success"]) / len(recent) * 100
            console.print(f"[bold green]Overall Avg Loss     : {avg:.4f}[/bold green]")
            console.print(f"[bold green]Success Rate         : {success_rate:.1f}%[/bold green]")
        console.rule("[bold green]NovaReasoner v2.6 — Strong Goal-Oriented Multi-Agent[/bold green]")
    
    def visualize(self, step):
        try:
            plt.figure(figsize=(9, 9))
            colors = ['blue', 'cyan']
            for i, pos in enumerate(self.env.agents):
                plt.scatter(pos[0], pos[1], c=colors[i], s=300, label=f'Agent {i}')
            plt.scatter(5.5, 5.5, c='lime', s=300, label='Goal', marker='*')
            plt.scatter(3, 0, c='brown', s=200, label='Tower')
            plt.scatter(4.5, 3, c='orange', s=150, label='Coffee')
            plt.title(f"v2.6 Multi-Agent - Step {step}")
            plt.xlim(0, 6.5); plt.ylim(0, 6.5)
            plt.grid(True); plt.legend()
            plt.show(block=False)
            plt.pause(0.6)
            plt.close()
        except:
            pass
    
    def model_based_search(self, state, horizon=12):
        best_action = 3
        best_score = float('-inf')
        state_t = torch.tensor(state, dtype=torch.float).unsqueeze(0)
        
        for action in range(4):
            score = 0.0
            sim = state_t.clone()
            for _ in range(horizon):
                act_t = torch.zeros(1, 4); act_t[0, action] = 1.0
                with torch.no_grad():
                    next_pred = self.world_model(sim, act_t)
                sim = next_pred
                goal_dist = torch.norm(next_pred - torch.tensor([[5.5, 5.5]], dtype=torch.float)).item()
                score -= goal_dist * 3.0   # Very strong goal bias
            if score > best_score:
                best_score = score
                best_action = action
        return best_action
    
    def reason(self, query_type: str, query: str):
        console.rule(f"[bold cyan]{query_type.upper()} Reasoning[/bold cyan]")
        console.print(f"Query: {query}")
        
        if query_type == "embodied":
            console.print("[yellow]🧠 Strong Goal-Oriented Multi-Agent Collaboration[/yellow]")
            total_loss = 0
            success = False
            episodes = 2
            
            for ep in range(episodes):
                state = self.env.reset()
                console.print(f"Episode {ep+1}: {self.env.get_state_description()}")
                
                for i in range(40):
                    action0 = self.model_based_search(state, horizon=12)
                    state, reward, done, _ = self.env.step(action0, agent_id=0)
                    
                    action1 = self.model_based_search(state, horizon=8) if i % 3 == 0 else 3
                    self.env.step(action1, agent_id=1)
                    
                    state_t = torch.tensor(state, dtype=torch.float).unsqueeze(0)
                    action_t = torch.zeros(1, 4); action_t[0, action0] = 1.0
                    next_t = torch.tensor(self.env.agents[0], dtype=torch.float).unsqueeze(0)
                    
                    self.world_model.store_transition(state_t, action_t, next_t)
                    loss = self.world_model.train_step()
                    total_loss += loss
                    
                    console.print(f"  Step {i+1}: A0:{action0} | A1:{action1} → {self.env.get_state_description()} | Loss {loss:.4f}")
                    if i % 5 == 0:
                        self.visualize(i+1)
                    if done:
                        console.print("[green]✅ Goal Achieved with Multi-Agent Collaboration![/green]")
                        success = True
                        break
            
            avg_loss = total_loss / (ep*40 + i + 1)
            self.save_stats(avg_loss, success, episodes)
            self.print_final_report()
            self.world_model.save()
        
        elif query_type == "causal":
            self.causal.intervene("gravity", False)
            self.causal.intervene("support", False)
            console.print("[red]Causal Outcome: Tower collapses + Coffee spills uncontrollably[/red]")
        
        else:
            if query_type == "commonsense":
                result = self.symbolic.evaluate_commonsense(query)
            else:
                result = self.symbolic.abstract_reasoning(query)
            console.print(result)
            self.multi_agent_debate(query)
            logic_result = self.logic.solve_syllogism(query)
            console.print(f"🔍 Logic Solver: {logic_result}")
        
        console.print(self.symbolic.reflect())
        console.print("")
    
    def multi_agent_debate(self, topic):
        console.print(f"[yellow]🤖 Multi-Agent Debate on: {topic}[/yellow]")
        console.print("Agent A (Neural): Pattern suggests possible.")
        console.print("Agent B (Symbolic): Counterexample invalidates.")
        console.print("Consensus: Logic Solver is final arbiter.")