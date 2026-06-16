# benchmark.py
from core.agent import NovaReasonerAgent
from rich.console import Console
from rich.table import Table
import time
import json
from datetime import datetime

console = Console()

class NovaReasonerBenchmark:
    def __init__(self):
        self.agent = NovaReasonerAgent()
        self.results = {}
        self.start_time = time.time()
    
    def run_test(self, qtype: str, query: str, name: str):
        console.rule(f"[bold cyan]{name}[/bold cyan]")
        start = time.time()
        try:
            self.agent.reason(qtype, query)
            duration = time.time() - start
            status = "✅ Completed"
        except Exception as e:
            duration = time.time() - start
            status = f"❌ Error"
        
        self.results[qtype] = {
            "name": name,
            "duration": round(duration, 3),
            "status": status
        }
        console.print(f"Duration: {duration:.3f}s | {status}")
    
    def run_full_suite(self):
        tests = [
            ("embodied", "Navigate safely in physics world avoiding tower collapse and spill", "Multi-Agent Embodied Navigation & Stacking"),
            ("causal", "What happens if gravity and support are both removed?", "Causal Counterfactual Reasoning"),
            ("commonsense", "block_tower", "Commonsense Physical Stability"),
            ("commonsense", "coffee_spill", "Commonsense Liquid Flow"),
            ("abstract", "All birds can fly. Penguins are birds.", "Abstract Reasoning with Counterexample"),
            ("abstract", "All A are B. C is A. Therefore C is B?", "Classic Syllogism"),
        ]
        
        for qtype, query, name in tests:
            self.run_test(qtype, query, name)
        
        self.print_summary()
        self.save_results()
    
    def print_summary(self):
        table = Table(title="NovaReasoner v2.7 Benchmark Results")
        table.add_column("Category", style="cyan")
        table.add_column("Test", style="white")
        table.add_column("Duration (s)", justify="right", style="yellow")
        table.add_column("Status", style="green")
        
        for r in self.results.values():
            table.add_row(r["name"].split()[0] if " " in r["name"] else r["name"], 
                         r["name"], f"{r['duration']:.3f}", r["status"])
        
        console.print(table)
        console.print(f"\n[bold green]Total Benchmark Time: {time.time() - self.start_time:.2f} seconds[/bold green]")
    
    def save_results(self):
        data = {
            "timestamp": datetime.now().isoformat(),
            "system": "NovaReasoner v2.7 (Hybrid Neurosymbolic Multi-Agent)",
            "hardware": "Dell Core i5 CPU-only",
            "transitions": 2889,
            "results": self.results
        }
        with open("benchmark_results.json", "w") as f:
            json.dump(data, f, indent=2)
        console.print("[green]Results saved to benchmark_results.json[/green]")

if __name__ == "__main__":
    benchmark = NovaReasonerBenchmark()
    benchmark.run_full_suite()