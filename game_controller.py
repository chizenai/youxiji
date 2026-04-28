# 游戏控制器 - 处理键盘和按钮输入映射
import pygame
from config import *

class GameController:
    def __init__(self):
        self.key_mappings = {
            pygame.K_UP: 'up',
            pygame.K_DOWN: 'down',
            pygame.K_LEFT: 'left',
            pygame.K_RIGHT: 'right',
            pygame.K_w: 'up',
            pygame.K_s: 'down',
            pygame.K_a: 'left',
            pygame.K_d: 'right',
            pygame.K_SPACE: 'confirm',
            pygame.K_RETURN: 'confirm',
            pygame.K_ESCAPE: 'back',
            pygame.K_r: 'restart',
            pygame.K_z: 'confirm',
            pygame.K_x: 'back'
        }
        
        self.key_states = {}
        self.last_key_time = {}
        
        self.repeat_delay = 250
        self.repeat_interval = 80
        
    def handle_event(self, event):
        actions = []
        
        if event.type == pygame.KEYDOWN:
            if event.key in self.key_mappings:
                action = self.key_mappings[event.key]
                if action not in self.key_states or not self.key_states[action]:
                    self.key_states[action] = True
                    self.last_key_time[action] = pygame.time.get_ticks()
                    actions.append(action)
        
        elif event.type == pygame.KEYUP:
            if event.key in self.key_mappings:
                action = self.key_mappings[event.key]
                self.key_states[action] = False
        
        current_time = pygame.time.get_ticks()
        for action, state in self.key_states.items():
            if state and action in ['up', 'down', 'left', 'right']:
                if current_time - self.last_key_time.get(action, 0) > self.repeat_delay:
                    actions.append(action)
                    self.last_key_time[action] = current_time - self.repeat_delay + self.repeat_interval
        
        return actions
    
    def is_key_pressed(self, action):
        return self.key_states.get(action, False)
