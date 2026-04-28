# 游戏机UI组件
import pygame
from config import *

class Button:
    def __init__(self, x, y, width, height, text='', color=BUTTON_COLOR, 
                 hover_color=BUTTON_HOVER, pressed_color=BUTTON_PRESSED, 
                 shadow_color=BUTTON_SHADOW, is_round=False, icon_type=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.pressed_color = pressed_color
        self.shadow_color = shadow_color
        self.is_round = is_round
        self.icon_type = icon_type
        
        self.is_hovered = False
        self.is_pressed = False
        self.press_animation = 0
        self.shadow_offset = 4
        
    def is_clicked(self, pos):
        if self.is_round:
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2
            dx = pos[0] - center_x
            dy = pos[1] - center_y
            return dx * dx + dy * dy <= (self.width // 2) * (self.width // 2)
        else:
            return self.x <= pos[0] <= self.x + self.width and \
                   self.y <= pos[1] <= self.y + self.height
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_clicked(event.pos):
                self.is_pressed = True
                return False
        elif event.type == pygame.MOUSEBUTTONUP:
            if self.is_pressed and self.is_clicked(event.pos):
                self.is_pressed = False
                return True
            self.is_pressed = False
        elif event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.is_clicked(event.pos)
        return False
    
    def draw(self, screen, font=None):
        if self.is_pressed:
            self.press_animation = min(8, self.press_animation + 2)
        else:
            self.press_animation = max(0, self.press_animation - 1)
        
        offset = self.press_animation
        
        if self.is_round:
            pygame.draw.circle(screen, self.shadow_color,
                             (self.x + self.width // 2 + 2, 
                              self.y + self.height // 2 + self.shadow_offset + offset),
                             self.width // 2)
        else:
            pygame.draw.rect(screen, self.shadow_color,
                           (self.x + 2, self.y + self.shadow_offset + offset, 
                            self.width, self.height), border_radius=8)
        
        current_color = self.pressed_color if self.is_pressed else \
                       (self.hover_color if self.is_hovered else self.color)
        
        if self.is_round:
            pygame.draw.circle(screen, current_color,
                             (self.x + self.width // 2, 
                              self.y + self.height // 2 + offset),
                             self.width // 2)
            pygame.draw.circle(screen, (min(255, current_color[0] + 50),
                                        min(255, current_color[1] + 50),
                                        min(255, current_color[2] + 50)),
                             (self.x + self.width // 3, 
                              self.y + self.height // 3 + offset),
                             self.width // 6)
            
            self._draw_icon(screen, current_color, offset)
        else:
            pygame.draw.rect(screen, current_color,
                           (self.x, self.y + offset, self.width, self.height), border_radius=8)
            pygame.draw.rect(screen, (min(255, current_color[0] + 30),
                                        min(255, current_color[1] + 30),
                                        min(255, current_color[2] + 30)),
                           (self.x + 5, self.y + 3 + offset, self.width - 10, self.height // 4), border_radius=4)
        
        if self.text and font:
            text_color = (26, 32, 44) if self.is_pressed else (255, 255, 255)
            text_surface = font.render(self.text, True, text_color)
            text_rect = text_surface.get_rect(center=(self.x + self.width // 2, 
                                                        self.y + self.height // 2 + offset))
            screen.blit(text_surface, text_rect)
    
    def _draw_icon(self, screen, color, offset):
        if self.icon_type is None:
            return
        
        center_x = self.x + self.width // 2
        center_y = self.y + self.height // 2 + offset
        size = self.width // 3
        
        icon_color = (26, 32, 44) if self.is_pressed else (255, 255, 255)
        
        if self.icon_type == 'up':
            points = [
                (center_x, center_y - size),
                (center_x - size, center_y + size // 2),
                (center_x + size, center_y + size // 2)
            ]
            pygame.draw.polygon(screen, icon_color, points)
        elif self.icon_type == 'down':
            points = [
                (center_x, center_y + size),
                (center_x - size, center_y - size // 2),
                (center_x + size, center_y - size // 2)
            ]
            pygame.draw.polygon(screen, icon_color, points)
        elif self.icon_type == 'left':
            points = [
                (center_x - size, center_y),
                (center_x + size // 2, center_y - size),
                (center_x + size // 2, center_y + size)
            ]
            pygame.draw.polygon(screen, icon_color, points)
        elif self.icon_type == 'right':
            points = [
                (center_x + size, center_y),
                (center_x - size // 2, center_y - size),
                (center_x - size // 2, center_y + size)
            ]
            pygame.draw.polygon(screen, icon_color, points)

class ConsoleUI:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts
        self._create_buttons()
    
    def _create_buttons(self):
        self.dpad_buttons = {
            'up': Button(
                DPAD_CENTER_X - DPAD_BUTTON_SIZE // 2,
                DPAD_CENTER_Y - DPAD_BUTTON_SIZE - DPAD_GAP,
                DPAD_BUTTON_SIZE, DPAD_BUTTON_SIZE,
                is_round=True, icon_type='up'
            ),
            'down': Button(
                DPAD_CENTER_X - DPAD_BUTTON_SIZE // 2,
                DPAD_CENTER_Y + DPAD_GAP,
                DPAD_BUTTON_SIZE, DPAD_BUTTON_SIZE,
                is_round=True, icon_type='down'
            ),
            'left': Button(
                DPAD_CENTER_X - DPAD_BUTTON_SIZE - DPAD_GAP,
                DPAD_CENTER_Y - DPAD_BUTTON_SIZE // 2,
                DPAD_BUTTON_SIZE, DPAD_BUTTON_SIZE,
                is_round=True, icon_type='left'
            ),
            'right': Button(
                DPAD_CENTER_X + DPAD_GAP,
                DPAD_CENTER_Y - DPAD_BUTTON_SIZE // 2,
                DPAD_BUTTON_SIZE, DPAD_BUTTON_SIZE,
                is_round=True, icon_type='right'
            )
        }
        
        func_container_x = WINDOW_WIDTH - 195
        func_container_width = 110
        func_btn_spacing = (func_container_width - 2 * FUNC_BUTTON_SIZE) // 3
        
        self.func_buttons = {
            'return': Button(
                func_container_x + func_btn_spacing,
                FUNC_BUTTONS_Y,
                FUNC_BUTTON_SIZE, FUNC_BUTTON_SIZE,
                '返回', color=FUNC_BUTTON_COLOR,
                hover_color=FUNC_BUTTON_HOVER,
                pressed_color=FUNC_BUTTON_PRESSED,
                shadow_color=FUNC_BUTTON_SHADOW
            ),
            'restart': Button(
                func_container_x + 2 * func_btn_spacing + FUNC_BUTTON_SIZE,
                FUNC_BUTTONS_Y,
                FUNC_BUTTON_SIZE, FUNC_BUTTON_SIZE,
                '重启', color=FUNC_BUTTON_COLOR,
                hover_color=FUNC_BUTTON_HOVER,
                pressed_color=FUNC_BUTTON_PRESSED,
                shadow_color=FUNC_BUTTON_SHADOW
            )
        }
        
        self.action_buttons = {
            'a': Button(
                WINDOW_WIDTH - 150, ACTION_BUTTONS_Y,
                ACTION_BUTTON_SIZE, ACTION_BUTTON_SIZE,
                'A', is_round=True
            ),
            'b': Button(
                WINDOW_WIDTH - 210, ACTION_BUTTONS_Y + 30,
                ACTION_BUTTON_SIZE, ACTION_BUTTON_SIZE,
                'B', is_round=True
            )
        }
    
    def handle_event(self, event):
        clicked_buttons = []
        
        for name, btn in self.dpad_buttons.items():
            if btn.handle_event(event):
                clicked_buttons.append(name)
        
        for name, btn in self.func_buttons.items():
            if btn.handle_event(event):
                clicked_buttons.append(name)
        
        for name, btn in self.action_buttons.items():
            if btn.handle_event(event):
                clicked_buttons.append(name)
        
        return clicked_buttons
    
    def draw_console(self):
        # 绘制游戏机外壳主体
        self._draw_console_body()
        self._draw_decorations()
    
    def _draw_console_body(self):
        # 主外壳
        pygame.draw.rect(self.screen, CONSOLE_SHADOW,
                        (15, 15, WINDOW_WIDTH - 30, WINDOW_HEIGHT - 30), border_radius=20)
        
        pygame.draw.rect(self.screen, CONSOLE_COLOR,
                        (10, 10, WINDOW_WIDTH - 20, WINDOW_HEIGHT - 20), border_radius=20)
        
        # 高光效果
        pygame.draw.rect(self.screen, CONSOLE_LIGHTER,
                        (20, 20, WINDOW_WIDTH - 40, 100), border_radius=15)
        
        # 底部阴影
        pygame.draw.rect(self.screen, CONSOLE_DARKER,
                        (20, WINDOW_HEIGHT - 50, WINDOW_WIDTH - 40, 30), border_radius=10)
        
        # 屏幕边框
        pygame.draw.rect(self.screen, (180, 140, 80),
                        (SCREEN_X - 15, SCREEN_Y - 15, SCREEN_WIDTH + 30, SCREEN_HEIGHT + 30), border_radius=10)
        
        pygame.draw.rect(self.screen, (150, 110, 60),
                        (SCREEN_X - 12, SCREEN_Y - 12, SCREEN_WIDTH + 24, SCREEN_HEIGHT + 24), border_radius=8)
    
    def _draw_decorations(self):
        # 顶部扬声器网格
        speaker_x = WINDOW_WIDTH // 2 - 50
        speaker_y = 25
        for i in range(5):
            for j in range(3):
                pygame.draw.circle(self.screen, CONSOLE_DARKER,
                                 (speaker_x + i * 25, speaker_y + j * 10), 3)
        
        # 底部装饰线
        pygame.draw.line(self.screen, CONSOLE_DARKER,
                        (40, WINDOW_HEIGHT - 25),
                        (WINDOW_WIDTH - 40, WINDOW_HEIGHT - 25), 2)
        
        # 方向键底座
        pygame.draw.circle(self.screen, CONSOLE_DARKER,
                         (DPAD_CENTER_X, DPAD_CENTER_Y),
                         DPAD_BUTTON_SIZE + 35)
        
        pygame.draw.circle(self.screen, CONSOLE_LIGHTER,
                         (DPAD_CENTER_X, DPAD_CENTER_Y),
                         DPAD_BUTTON_SIZE + 25)
        
        # 功能键底座
        pygame.draw.rect(self.screen, CONSOLE_DARKER,
                        (WINDOW_WIDTH - 200, FUNC_BUTTONS_Y - 10, 120, FUNC_BUTTON_SIZE + 20),
                        border_radius=10)
        
        pygame.draw.rect(self.screen, CONSOLE_LIGHTER,
                        (WINDOW_WIDTH - 195, FUNC_BUTTONS_Y - 5, 110, FUNC_BUTTON_SIZE + 10),
                        border_radius=8)
    
    def draw_buttons(self):
        # 绘制方向键
        for btn in self.dpad_buttons.values():
            btn.draw(self.screen, self.fonts['large'])
        
        # 绘制功能键
        for btn in self.func_buttons.values():
            btn.draw(self.screen, self.fonts['small'])
        
        # 绘制动作按钮
        self.action_buttons['a'].draw(self.screen, self.fonts['large'])
        self.action_buttons['b'].draw(self.screen, self.fonts['large'])
