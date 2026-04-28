# 游戏控制器 - 处理键盘和按钮输入映射
import pygame
from config import *

class GameController:
    def __init__(self):
        # 键盘映射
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
        
        # 按钮点击映射
        self.button_mappings = {
            'up': 'up',
            'down': 'down',
            'left': 'left',
            'right': 'right',
            'a': 'confirm',
            'b': 'back',
            'return': 'back',
            'restart': 'restart'
        }
        
        # 按键状态
        self.key_states = {}
        self.button_states = {}
        
        # 延迟重复输入
        self.repeat_delay = 200
        self.repeat_interval = 50
        self.last_key_time = {}
        
    def handle_event(self, event):
        actions = []
        
        # 处理键盘事件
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
        
        # 处理重复输入（用于持续按键）
        current_time = pygame.time.get_ticks()
        for action, state in self.key_states.items():
            if state and action in ['up', 'down', 'left', 'right']:
                if current_time - self.last_key_time.get(action, 0) > self.repeat_delay:
                    actions.append(action)
                    self.last_key_time[action] = current_time - self.repeat_delay + self.repeat_interval
        
        return actions
    
    def handle_button_click(self, button_name):
        """处理UI按钮点击"""
        if button_name in self.button_mappings:
            return [self.button_mappings[button_name]]
        return []
    
    def is_key_pressed(self, action):
        """检查某个动作是否被按下"""
        return self.key_states.get(action, False)
