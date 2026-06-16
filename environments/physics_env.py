# environments/physics_env.py
import numpy as np

class PhysicsWorld:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.agents = [np.array([0.0, 0.0]), np.array([1.0, 0.0])]  # Agent 0 and Agent 1
        self.objects = {
            "tower": {"pos": np.array([3.0, 0.0]), "height": 4.0, "stable": True},
            "coffee": {"pos": np.array([4.5, 3.0]), "spilled": False, "volume": 1.0},
            "loose_block1": {"pos": np.array([1.5, 1.0]), "height": 1.0, "stable": True},
            "loose_block2": {"pos": np.array([5.0, 1.0]), "height": 1.0, "stable": True},
            "puddle": {"pos": np.array([4.0, 0.0]), "size": 0.0}
        }
        self.gravity = True
        self.support = True
        return self.agents[0].copy()
    
    def step(self, action, agent_id=0):
        moves = np.array([[0, 0.8], [0, -0.8], [-0.8, 0], [0.8, 0]])
        self.agents[agent_id] += moves[action % 4]
        self.agents[agent_id] = np.clip(self.agents[agent_id], 0, 6.0)
        
        # === Collaborative Stacking ===
        for ag in self.agents:
            near_tower = np.linalg.norm(ag - self.objects["tower"]["pos"]) < 1.4
            if near_tower and self.objects["tower"]["stable"]:
                self.objects["tower"]["height"] += 0.7   # Team effort bonus
                self.objects["tower"]["stable"] = True
        
        # Loose block help
        for b in ["loose_block1", "loose_block2"]:
            for ag in self.agents:
                if np.linalg.norm(ag - self.objects[b]["pos"]) < 1.3:
                    self.objects[b]["stable"] = True
        
        # Tower collapse
        if not self.support and self.objects["tower"]["height"] > 0:
            self.objects["tower"]["stable"] = False
            self.objects["tower"]["height"] = max(0, self.objects["tower"]["height"] - 1.5)
        
        # === Liquid Flow (Collaborative) ===
        if not self.objects["coffee"]["spilled"]:
            for ag in self.agents:
                dist = np.linalg.norm(ag - self.objects["coffee"]["pos"])
                if dist < 1.4 or (not self.objects["tower"]["stable"]):
                    self.objects["coffee"]["spilled"] = True
                    self.objects["coffee"]["volume"] = 0.0
                    self.objects["puddle"]["size"] = 1.5
                    break
        
        if self.objects["puddle"]["size"] > 0:
            self.objects["puddle"]["size"] += 0.15
        
        # Team reward
        avg_dist = np.mean([np.linalg.norm(ag - np.array([5.5, 5.5])) for ag in self.agents])
        reward = 250 if avg_dist < 0.8 else -1
        done = reward > 0
        return self.agents[0].copy(), reward, done, {}
    
    def get_state_description(self):
        tower = "stable" if self.objects["tower"]["stable"] else "collapsed"
        coffee = "spilled" if self.objects["coffee"]["spilled"] else f"intact ({self.objects['coffee']['volume']:.1f})"
        puddle = f"size {self.objects['puddle']['size']:.1f}" if self.objects["puddle"]["size"] > 0 else "none"
        return (f"Tower: {tower} ({self.objects['tower']['height']:.1f} blocks) | "
                f"Coffee: {coffee} | Puddle: {puddle} | Loose blocks: 2 | "
                f"Agents: 2 at {[ag.round(1) for ag in self.agents]}")