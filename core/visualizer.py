# # core/visualizer.py
# import pygame
# import sys

# class PhysicsVisualizer:
#     def __init__(self):
#         pygame.init()
#         self.width = 700
#         self.height = 700
#         self.screen = pygame.display.set_mode((self.width, self.height))
#         pygame.display.set_caption("NovaReasoner - Physics World")
#         self.clock = pygame.time.Clock()
#         self.font = pygame.font.SysFont(None, 24)
    
#     def draw(self, agent_pos, tower_height, coffee_spilled, step):
#         self.screen.fill((30, 30, 40))
        
#         # Goal
#         pygame.draw.circle(self.screen, (0, 255, 0), (550, 550), 25)
        
#         # Tower
#         color = (139, 69, 19) if tower_height > 0 else (100, 100, 100)
#         pygame.draw.rect(self.screen, color, (280, 400 - tower_height*40, 60, tower_height*40))
        
#         # Coffee
#         color = (255, 165, 0) if not coffee_spilled else (139, 0, 0)
#         pygame.draw.circle(self.screen, color, (450, 250), 20)
        
#         # Agent
#         pygame.draw.circle(self.screen, (0, 100, 255), (int(agent_pos[0]*100), int(600 - agent_pos[1]*100)), 18)
        
#         # Text
#         text = self.font.render(f"Step: {step} | Tower: {tower_height} | Coffee: {'Spilled' if coffee_spilled else 'Intact'}", True, (255,255,255))
#         self.screen.blit(text, (10, 10))
        
#         pygame.display.flip()
#         self.clock.tick(8)
    
#     def close(self):
#         pygame.quit()

# core/visualizer.py
# import pygame
# import sys

# class PhysicsVisualizer:
#     def __init__(self):
#         pygame.init()
#         self.width = 700
#         self.height = 700
#         self.screen = pygame.display.set_mode((self.width, self.height))
#         pygame.display.set_caption("NovaReasoner v2.6 - Multi-Agent Physics")
#         self.clock = pygame.time.Clock()
#         self.font = pygame.font.SysFont(None, 24)
    
#     def draw(self, env):
#         self.screen.fill((240, 240, 255))
        
#         # Goal
#         pygame.draw.circle(self.screen, (0, 200, 0), (int(5.5*100), int(5.5*100)), 25)
        
#         # Tower
#         tower_x = int(env.objects["tower"]["pos"][0] * 100)
#         tower_h = int(env.objects["tower"]["height"] * 30)
#         pygame.draw.rect(self.screen, (139, 69, 19), (tower_x-40, 600-tower_h, 80, tower_h))
        
#         # Coffee
#         coffee_x = int(env.objects["coffee"]["pos"][0] * 100)
#         coffee_y = int(env.objects["coffee"]["pos"][1] * 100)
#         color = (255, 165, 0) if not env.objects["coffee"]["spilled"] else (100, 100, 200)
#         pygame.draw.circle(self.screen, color, (coffee_x, coffee_y), 22)
        
#         # Puddle
#         if env.objects["puddle"]["size"] > 0:
#             pygame.draw.circle(self.screen, (0, 100, 200), 
#                              (int(env.objects["puddle"]["pos"][0]*100), 
#                               int(env.objects["puddle"]["pos"][1]*100)), 
#                              int(env.objects["puddle"]["size"]*12))
        
#         # Agents
#         colors = [(0, 0, 255), (0, 200, 255)]
#         for i, pos in enumerate(env.agents):
#             pygame.draw.circle(self.screen, colors[i], (int(pos[0]*100), int(pos[1]*100)), 18)
#             text = self.font.render(f"A{i}", True, (255,255,255))
#             self.screen.blit(text, (int(pos[0]*100)-10, int(pos[1]*100)-10))
        
#         # Info
#         info = self.font.render(f"Tower: {env.objects['tower']['height']:.1f} | Puddle: {env.objects['puddle']['size']:.1f}", True, (0,0,0))
#         self.screen.blit(info, (10, 10))
        
#         pygame.display.flip()
#         self.clock.tick(8)
    
#     def close(self):
#         pygame.quit()

import pygame
import sys

class PhysicsVisualizer:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((720, 720))
        pygame.display.set_caption("NovaReasoner v2.7 — Multi-Agent Physics Simulation")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 20)
        self.big_font = pygame.font.SysFont("consolas", 28)
    
    def draw(self, env):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        self.screen.fill((20, 25, 40))
        
        # Goal
        pygame.draw.circle(self.screen, (0, 255, 100), (550, 550), 35)
        text = self.big_font.render("GOAL", True, (0, 255, 100))
        self.screen.blit(text, (510, 520))
        
        # Tower
        tx = int(env.objects["tower"]["pos"][0] * 100)
        th = int(env.objects["tower"]["height"] * 28)
        pygame.draw.rect(self.screen, (139, 69, 19), (tx-45, 620-th, 90, th))
        
        # Coffee
        cx = int(env.objects["coffee"]["pos"][0] * 100)
        cy = int(env.objects["coffee"]["pos"][1] * 100)
        color = (255, 140, 0) if not env.objects["coffee"]["spilled"] else (70, 130, 180)
        pygame.draw.circle(self.screen, color, (cx, cy), 28)
        
        # Puddle
        if env.objects["puddle"]["size"] > 0:
            px = int(env.objects["puddle"]["pos"][0] * 100)
            py = int(env.objects["puddle"]["pos"][1] * 100)
            pygame.draw.circle(self.screen, (0, 80, 180), (px, py), int(env.objects["puddle"]["size"] * 18))
        
        # Agents
        colors = [(30, 144, 255), (0, 255, 255)]
        for i, pos in enumerate(env.agents):
            ax = int(pos[0] * 100)
            ay = int(pos[1] * 100)
            pygame.draw.circle(self.screen, colors[i], (ax, ay), 24)
            label = self.font.render(f"A{i}", True, (255,255,255))
            self.screen.blit(label, (ax-10, ay-12))
        
        # Info
        info = self.font.render(f"Tower: {env.objects['tower']['height']:.1f} blocks | Puddle: {env.objects['puddle']['size']:.1f}", True, (255,255,255))
        self.screen.blit(info, (15, 15))
        
        pygame.display.flip()
        self.clock.tick(15)   # Smooth but not too fast
    
    def close(self):
        pygame.quit()