# main.py
from core.agent import NovaReasonerAgent
from rich.console import Console

console = Console()

def main():
    console.rule("[bold magenta]🚀 NovaReasoner v1.1 - Priority Focused Upgrade[/bold magenta]")
    agent = NovaReasonerAgent()
    
    tests = [
        ("embodied", "Navigate safely in physics world avoiding tower collapse and spill"),
        ("causal", "What if gravity and support are removed?"),
        ("commonsense", "block_tower"),
        ("abstract", "All birds can fly. Penguins are birds."),
    ]
    
    for qtype, q in tests:
        agent.reason(qtype, q)
    
    console.rule("[bold green]NovaReasoner v1.1 Complete[/bold green]")

if __name__ == "__main__":
    main()