# core/causal_graph.py
import networkx as nx

class CausalGraph:
    def __init__(self):
        self.G = nx.DiGraph()
        self.state = {"gravity": True, "support": True, "push": False}
    
    def add_causal_link(self, cause, effect):
        self.G.add_edge(cause, effect)
    
    def intervene(self, variable: str, value):
        old = self.state.get(variable, None)
        self.state[variable] = value
        print(f"   → Intervened: {variable} = {value} (was {old})")
        
        # Simple propagation
        effects = list(nx.descendants(self.G, variable)) if variable in self.G else []
        return f"New outcome: {variable} changed → affects {effects if effects else 'downstream factors'}"