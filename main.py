# main.py
from core.agent import NovaReasonerAgent
from rich.console import Console

console = Console()

def main():
    console.rule("[bold magenta]🚀 NovaReasoner v2.8 - Hybrid + Broad Knowledge[/bold magenta]")
    agent = NovaReasonerAgent()
    
    console.print("\n[bold cyan]=== Testing All Reasoning Modes ===[/bold cyan]\n")
    
    tests = [
        ("embodied", "Navigate safely in physics world avoiding tower collapse and spill"),
        ("causal", "What if gravity and support are removed?"),
        ("commonsense", "block_tower"),
        ("abstract", "All birds can fly. Penguins are birds."),
    ]
    
    for qtype, q in tests:
        console.rule(f"[bold yellow]Testing: {qtype.upper()}[/bold yellow]")
        agent.reason(qtype, q)
    
    # ====================== NEW: Breadth of Knowledge Tests ======================
    console.print("\n[bold cyan]=== Testing Broad Knowledge (New Capability) ===[/bold cyan]\n")
    
    broad_queries = [
        "What is the capital of Japan and its approximate population?",
        "Explain quantum entanglement in simple terms.",
        "Who developed the theory of relativity and what is E=mc²?",
        "What are the seven continents of Earth?",
        "How does photosynthesis work?",
    ]
    
    for query in broad_queries:
        agent.broad_knowledge_query(query)   # New method we added
    
    console.rule("[bold green]NovaReasoner v2.8 Complete - All Modes Tested[/bold green]")

if __name__ == "__main__":
    main()