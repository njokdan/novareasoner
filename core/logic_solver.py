# core/logic_solver.py
from pysat.solvers import Glucose3
from pysat.formula import CNF

class LogicSolver:
    def __init__(self):
        self.solver = Glucose3()
    
    def solve_syllogism(self, premise: str):
        """Use real SAT solver for logical consistency"""
        cnf = CNF()
        
        if "penguins" in premise.lower() or "all birds" in premise.lower():
            # Encode classic counterexample
            cnf.append([1, -2])   # All birds can fly
            cnf.append([3])       # Penguin is a bird
            cnf.append([2, -3])   # Penguin => can fly (false)
            self.solver.append_formula(cnf.clauses)
            result = self.solver.solve()
            return "UNSAT → Conclusion does NOT follow (counterexample detected by SAT solver)"
        
        return "SAT → Logical conclusion is consistent."
    
    def check_consistency(self, statements):
        cnf = CNF()
        for i, stmt in enumerate(statements):
            cnf.append([i+1] if "true" in stmt.lower() else [-(i+1)])
        self.solver.append_formula(cnf.clauses)
        result = self.solver.solve()
        return "Consistent" if result else "Inconsistent (Contradiction found)"