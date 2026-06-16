# core/world_model.py
import torch
import torch.nn as nn
import torch.optim as optim
from collections import deque
import random
import joblib
import os

class SimpleWorldModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Linear(6, 128)
        self.hidden = nn.Linear(128, 64)
        self.predictor = nn.Linear(64, 2)
        self.optimizer = optim.Adam(self.parameters(), lr=0.012)
        self.replay_buffer = deque(maxlen=20000)
        self.model_path = "world_model.pth"
        self.buffer_path = "replay_buffer.pkl"
    
    def forward(self, state, action):
        x = torch.cat([state.float(), action.float()], dim=-1)
        x = torch.relu(self.encoder(x))
        x = torch.relu(self.hidden(x))
        return self.predictor(x)
    
    def store_transition(self, state, action, next_state):
        self.replay_buffer.append((state.clone(), action.clone(), next_state.clone()))
    
    def train_step(self):
        if len(self.replay_buffer) < 32:
            return 0.0
        batch = random.sample(self.replay_buffer, 32)
        states = torch.stack([s[0] for s in batch])
        actions = torch.stack([s[1] for s in batch])
        next_states = torch.stack([s[2] for s in batch])
        
        self.optimizer.zero_grad()
        pred = self.forward(states, actions)
        loss = torch.nn.functional.mse_loss(pred, next_states.float())
        loss.backward()
        self.optimizer.step()
        return loss.item()
    
    def save(self):
        torch.save(self.state_dict(), self.model_path)
        joblib.dump(list(self.replay_buffer), self.buffer_path)
        print("💾 World Model & Buffer Saved")
    
    def load(self):
        if os.path.exists(self.model_path):
            self.load_state_dict(torch.load(self.model_path, weights_only=True))
            print("📂 World Model Loaded")
        if os.path.exists(self.buffer_path):
            loaded = joblib.load(self.buffer_path)
            self.replay_buffer.extend(loaded)
            print(f"📂 Replay Buffer Loaded ({len(self.replay_buffer)} transitions)")