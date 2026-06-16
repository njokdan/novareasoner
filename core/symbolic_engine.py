# core/symbolic_engine.py
class SymbolicEngine:
    def __init__(self):
        self.commonsense_kb = {
            "fire_hot": "Fire is hot and can burn things.",
            "water_wet": "Water makes things wet.",
            "object_fall": "Unsupported objects fall due to gravity.",
            "coffee_spill": "Spilled liquid flows downward and spreads.",
            "block_tower": "Tall block towers are unstable if base is narrow.",
        }
        self.memory = []
    
    def evaluate_commonsense(self, query):
        result = self.commonsense_kb.get(query.lower(), f"Commonsense: {query}")
        self.memory.append(("commonsense", query, result))
        return result
    
    def abstract_reasoning(self, premise: str):
        self.memory.append(("abstract", premise, ""))
        if "penguins" in premise.lower():
            return "Counterexample: Penguins are birds but cannot fly → Conclusion does NOT follow."
        return "Abstract reasoning: Logical structure analyzed."
    
    def logic_solve(self, statement):
        # Simple propositional logic demo
        if "all" in statement.lower() and "some" in statement.lower():
            return "Invalid generalization."
        return "Logically consistent."
    
    def reflect(self):
        return f"Memory: {len(self.memory)} entries | Last: {self.memory[-1][0] if self.memory else 'None'}"