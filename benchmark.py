# benchmark.py
from core.agent import NovaReasonerAgent
from rich.console import Console
import time

console = Console()

def run_benchmark():
    console.rule("[bold magenta]🚀 NovaReasoner Benchmark Suite vs LLMs[/bold magenta]")
    agent = NovaReasonerAgent()
    
    tests = [
        # Embodied
        ("embodied", "Navigate safely in physics world avoiding tower collapse and spill"),
        
        # Causal
        ("causal", "What happens if gravity and support are both removed?"),
        
        # Commonsense
        ("commonsense", "block_tower"),
        ("commonsense", "coffee_spill"),
        
        # Abstract
        ("abstract", "All birds can fly. Penguins are birds."),
        ("abstract", "All A are B. C is A. Therefore C is B?"),
    ]
    
    results = []
    
    for qtype, query in tests:
        start = time.time()
        console.rule(f"Testing: {qtype.upper()}")
        agent.reason(qtype, query)
        duration = time.time() - start
        results.append({"type": qtype, "time": round(duration, 2)})
    
    console.rule("[bold green]Benchmark Summary[/bold green]")
    for r in results:
        console.print(f"{r['type'].upper():12} → {r['time']:5.2f}s")
    
    console.print("\n[bold]How to compare with LLMs:[/bold]")
    console.print("1. Copy the same queries into Claude/GPT/Gemini")
    console.print("2. Score each on correctness, robustness, and explanation quality (0-10)")
    console.print("3. Compare with NovaReasoner's behavior and dashboard metrics.")

if __name__ == "__main__":
    run_benchmark()