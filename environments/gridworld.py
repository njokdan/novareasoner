# environments/gridworld.py
import gymnasium as gym
import numpy as np
from collections import deque

class ObstacleGridWorld(gym.Env):
    def __init__(self, size=6):
        self.size = size
        self.observation_space = gym.spaces.Box(0, size-1, shape=(2,), dtype=int)
        self.action_space = gym.spaces.Discrete(4)
        self.reset()

    def reset(self):
        self.agent_pos = np.array([0, 0])
        self.goal_pos = np.array([self.size-1, self.size-1])
        self.obstacles = {(2,2), (2,3), (3,2), (4,3)}  # some blocks
        return self.agent_pos.copy(), {}

    def step(self, action):
        moves = [(-1,0), (1,0), (0,-1), (0,1)]
        delta = moves[action]
        new_pos = self.agent_pos + delta
        if (0 <= new_pos[0] < self.size and 0 <= new_pos[1] < self.size and 
            tuple(new_pos) not in self.obstacles):
            self.agent_pos = new_pos
        reward = 20 if np.array_equal(self.agent_pos, self.goal_pos) else -1
        done = np.array_equal(self.agent_pos, self.goal_pos)
        return self.agent_pos.copy(), reward, done, False, {}

    def find_path(self):
        start = tuple(self.agent_pos)
        goal = tuple(self.goal_pos)
        queue = deque([(start, [])])
        visited = set([start])
        
        while queue:
            (x, y), path = queue.popleft()
            if (x, y) == goal:
                return path
            for action, (dx, dy) in enumerate([(-1,0),(1,0),(0,-1),(0,1)]):
                nx, ny = x + dx, y + dy
                if (0 <= nx < self.size and 0 <= ny < self.size and 
                    (nx, ny) not in self.obstacles and (nx, ny) not in visited):
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [action]))
        return []