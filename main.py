# 复古游戏机 - 主程序
import pygame
import sys
import os
from config import *
from console_ui import ConsoleUI
from tetris_game import TetrisGame
from linklink_game import LinkLinkGame

class RetroGameConsole:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('复古游戏机')
        
        self.clock = pygame.time.Clock()
        
        self._init_key_repeat()
        
        self._show_loading_screen("正在加载字体...")
        self.fonts = self._load_fonts()
        
        self._show_loading_screen("正在初始化界面...")
        self.console_ui = ConsoleUI(self.screen, self.fonts)
        
        self.current_state = STATE_MENU
        self.running = True
        
        self._show_loading_screen("正在加载游戏...")
        self.tetris_game = TetrisGame(self.screen, self.fonts)
        self.linklink_game = LinkLinkGame(self.screen, self.fonts)
        
        self.menu_items = ['俄罗斯方块', '连连看']
        self.selected_menu_item = 0
    
    def _init_key_repeat(self):
        pygame.key.set_repeat(200, 50)
    
    def _show_loading_screen(self, message):
        self.screen.fill(CONSOLE_COLOR)
        
        title_font = pygame.font.Font(None, 48)
        title = title_font.render("Retro Game Console", True, (26, 32, 44))
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
        self.screen.blit(title, title_rect)
        
        progress_bar_width = 300
        progress_bar_height = 20
        progress_bar_x = (WINDOW_WIDTH - progress_bar_width) // 2
        progress_bar_y = WINDOW_HEIGHT // 2
        
        pygame.draw.rect(self.screen, (26, 32, 44),
                        (progress_bar_x - 2, progress_bar_y - 2, 
                         progress_bar_width + 4, progress_bar_height + 4),
                        border_radius=5)
        
        pygame.draw.rect(self.screen, (180, 180, 180),
                        (progress_bar_x, progress_bar_y, 
                         progress_bar_width, progress_bar_height),
                        border_radius=5)
        
        pygame.draw.rect(self.screen, (255, 221, 136),
                        (progress_bar_x, progress_bar_y, 
                         progress_bar_width // 3, progress_bar_height),
                        border_radius=5)
        
        message_font = pygame.font.Font(None, 24)
        message_text = message_font.render(message, True, (26, 32, 44))
        message_rect = message_text.get_rect(center=(WINDOW_WIDTH // 2, progress_bar_y + 40))
        self.screen.blit(message_text, message_rect)
        
        hint_font = pygame.font.Font(None, 18)
        hint = hint_font.render("Loading... Please wait", True, (100, 100, 100))
        hint_rect = hint.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50))
        self.screen.blit(hint, hint_rect)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
    
    def _load_fonts(self):
        fonts = {}
        
        preferred_fonts = [
            'simhei',
            'microsoftyahei',
            'msyh',
            'simsun',
            'simkai'
        ]
        
        font_loaded = False
        used_font_name = None
        
        for font_name in preferred_fonts:
            try:
                fonts['small'] = pygame.font.SysFont(font_name, FONT_SIZE_SMALL)
                fonts['medium'] = pygame.font.SysFont(font_name, FONT_SIZE_MEDIUM)
                fonts['large'] = pygame.font.SysFont(font_name, FONT_SIZE_LARGE)
                fonts['title'] = pygame.font.SysFont(font_name, FONT_SIZE_TITLE)
                font_loaded = True
                used_font_name = font_name
                print(f"Successfully loaded font: {font_name}")
                break
            except Exception as e:
                print(f"Failed to load font {font_name}: {e}")
                continue
        
        if not font_loaded:
            try:
                font_paths = [
                    'C:/Windows/Fonts/simhei.ttf',
                    'C:/Windows/Fonts/msyh.ttc',
                    'C:/Windows/Fonts/simsun.ttc',
                    'C:/Windows/Fonts/simkai.ttf'
                ]
                
                for font_path in font_paths:
                    if os.path.exists(font_path):
                        try:
                            fonts['small'] = pygame.font.Font(font_path, FONT_SIZE_SMALL)
                            fonts['medium'] = pygame.font.Font(font_path, FONT_SIZE_MEDIUM)
                            fonts['large'] = pygame.font.Font(font_path, FONT_SIZE_LARGE)
                            fonts['title'] = pygame.font.Font(font_path, FONT_SIZE_TITLE)
                            font_loaded = True
                            used_font_name = font_path
                            print(f"Successfully loaded font from path: {font_path}")
                            break
                        except Exception as e:
                            print(f"Failed to load font from path {font_path}: {e}")
                            continue
            except Exception as e:
                print(f"Error loading fonts from paths: {e}")
        
        if not font_loaded:
            try:
                system_fonts = pygame.font.get_fonts()
                for font_name in system_fonts:
                    font_lower = font_name.lower()
                    if ('hei' in font_lower or 'kai' in font_lower or 
                        'song' in font_lower or 'fang' in font_lower or 
                        'chinese' in font_lower or 'china' in font_lower or
                        'cjk' in font_lower or 'zh' in font_lower or
                        'cn' in font_lower or 'sc' in font_lower):
                        try:
                            fonts['small'] = pygame.font.SysFont(font_name, FONT_SIZE_SMALL)
                            fonts['medium'] = pygame.font.SysFont(font_name, FONT_SIZE_MEDIUM)
                            fonts['large'] = pygame.font.SysFont(font_name, FONT_SIZE_LARGE)
                            fonts['title'] = pygame.font.SysFont(font_name, FONT_SIZE_TITLE)
                            font_loaded = True
                            used_font_name = font_name
                            print(f"Successfully loaded system font: {font_name}")
                            break
                        except Exception as e:
                            print(f"Failed to load system font {font_name}: {e}")
                            continue
            except Exception as e:
                print(f"Error loading system fonts: {e}")
        
        if not font_loaded:
            print("Warning: No Chinese font found, using default font")
            fonts['small'] = pygame.font.Font(None, FONT_SIZE_SMALL)
            fonts['medium'] = pygame.font.Font(None, FONT_SIZE_MEDIUM)
            fonts['large'] = pygame.font.Font(None, FONT_SIZE_LARGE)
            fonts['title'] = pygame.font.Font(None, FONT_SIZE_TITLE)
        
        return fonts
    
    def run(self):
        while self.running:
            self.clock.tick(60)
            self._handle_events()
            self._update()
            self._render()
            
        pygame.quit()
        sys.exit()
    
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                print(f"Key pressed: {event.key} (pygame.K_UP={pygame.K_UP}, pygame.K_w={pygame.K_w})")
                self._handle_key_down(event.key)
            
            clicked_buttons = self.console_ui.handle_event(event)
            if clicked_buttons:
                for btn in clicked_buttons:
                    self._handle_button_click(btn)
            
            if self.current_state == STATE_TETRIS:
                self.tetris_game.handle_event(event)
            elif self.current_state == STATE_LINKLINK:
                self.linklink_game.handle_event(event)
    
    def _handle_key_down(self, key):
        print(f"_handle_key_down called with key: {key}")
        print(f"Current state: {self.current_state}")
        
        if key == pygame.K_UP or key == pygame.K_w:
            print("Handling UP/W key")
            self._handle_up()
        elif key == pygame.K_DOWN or key == pygame.K_s:
            print("Handling DOWN/S key")
            self._handle_down()
        elif key == pygame.K_LEFT or key == pygame.K_a:
            print("Handling LEFT/A key")
            self._handle_left()
        elif key == pygame.K_RIGHT or key == pygame.K_d:
            print("Handling RIGHT/D key")
            self._handle_right()
        elif key == pygame.K_SPACE or key == pygame.K_RETURN or key == pygame.K_z:
            print("Handling SPACE/ENTER/Z key")
            self._handle_confirm()
        elif key == pygame.K_ESCAPE or key == pygame.K_x:
            print("Handling ESCAPE/X key")
            self._handle_back()
        elif key == pygame.K_r:
            print("Handling R key")
            self._handle_restart()
        elif key == pygame.K_p:
            print("Handling P key")
            self._handle_pause()
        else:
            print(f"Key {key} not handled")
    
    def _handle_button_click(self, btn_name):
        if btn_name == 'up':
            self._handle_up()
        elif btn_name == 'down':
            self._handle_down()
        elif btn_name == 'left':
            self._handle_left()
        elif btn_name == 'right':
            self._handle_right()
        elif btn_name == 'a':
            self._handle_confirm()
        elif btn_name == 'b':
            self._handle_back()
        elif btn_name == 'return':
            self._handle_back()
        elif btn_name == 'restart':
            self._handle_restart()
    
    def _handle_up(self):
        print(f"_handle_up called, current state: {self.current_state}")
        if self.current_state == STATE_MENU:
            print("Handling UP in MENU state")
            self.selected_menu_item = (self.selected_menu_item - 1) % len(self.menu_items)
            print(f"Selected menu item: {self.selected_menu_item}")
        elif self.current_state == STATE_TETRIS:
            print("Handling UP in TETRIS state")
            self.tetris_game.rotate()
        elif self.current_state == STATE_LINKLINK:
            print("Handling UP in LINKLINK state")
            self.linklink_game.move_up()
    
    def _handle_down(self):
        print(f"_handle_down called, current state: {self.current_state}")
        if self.current_state == STATE_MENU:
            print("Handling DOWN in MENU state")
            self.selected_menu_item = (self.selected_menu_item + 1) % len(self.menu_items)
            print(f"Selected menu item: {self.selected_menu_item}")
        elif self.current_state == STATE_TETRIS:
            print("Handling DOWN in TETRIS state")
            self.tetris_game.move_down()
        elif self.current_state == STATE_LINKLINK:
            print("Handling DOWN in LINKLINK state")
            self.linklink_game.move_down()
    
    def _handle_left(self):
        print(f"_handle_left called, current state: {self.current_state}")
        if self.current_state == STATE_TETRIS:
            print("Handling LEFT in TETRIS state")
            self.tetris_game.move_left()
        elif self.current_state == STATE_LINKLINK:
            print("Handling LEFT in LINKLINK state")
            self.linklink_game.move_left()
    
    def _handle_right(self):
        print(f"_handle_right called, current state: {self.current_state}")
        if self.current_state == STATE_TETRIS:
            print("Handling RIGHT in TETRIS state")
            self.tetris_game.move_right()
        elif self.current_state == STATE_LINKLINK:
            print("Handling RIGHT in LINKLINK state")
            self.linklink_game.move_right()
    
    def _handle_confirm(self):
        print(f"_handle_confirm called, current state: {self.current_state}")
        if self.current_state == STATE_MENU:
            print("Handling CONFIRM in MENU state")
            if self.selected_menu_item == 0:
                print("Starting TETRIS game")
                self.current_state = STATE_TETRIS
                self.tetris_game.start_game()
            elif self.selected_menu_item == 1:
                print("Starting LINKLINK game")
                self.current_state = STATE_LINKLINK
                self.linklink_game.start_game()
        elif self.current_state == STATE_TETRIS:
            print("Handling CONFIRM in TETRIS state")
            self.tetris_game._hard_drop()
        elif self.current_state == STATE_LINKLINK:
            print("Handling CONFIRM in LINKLINK state")
            self.linklink_game.select()
    
    def _handle_back(self):
        print(f"_handle_back called, current state: {self.current_state}")
        if self.current_state == STATE_MENU:
            print("Exiting game from MENU state")
            self.running = False
        elif self.current_state in [STATE_TETRIS, STATE_LINKLINK]:
            print("Returning to MENU from game state")
            self.current_state = STATE_MENU
    
    def _handle_restart(self):
        print(f"_handle_restart called, current state: {self.current_state}")
        if self.current_state == STATE_TETRIS:
            print("Restarting TETRIS game")
            self.tetris_game.start_game()
        elif self.current_state == STATE_LINKLINK:
            print("Restarting LINKLINK game")
            self.linklink_game.start_game()
    
    def _handle_pause(self):
        print(f"_handle_pause called, current state: {self.current_state}")
        if self.current_state == STATE_TETRIS:
            print("Toggling pause in TETRIS game")
            self.tetris_game.paused = not self.tetris_game.paused
            print(f"Paused: {self.tetris_game.paused}")
        elif self.current_state == STATE_LINKLINK:
            print("Toggling pause in LINKLINK game")
            self.linklink_game.paused = not self.linklink_game.paused
            print(f"Paused: {self.linklink_game.paused}")
    
    def _update(self):
        if self.current_state == STATE_TETRIS:
            self.tetris_game.update()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.update()
    
    def _render(self):
        self.screen.fill(CONSOLE_COLOR)
        
        self.console_ui.draw_console()
        
        self._draw_screen_content()
        
        self.console_ui.draw_buttons()
        
        pygame.display.flip()
    
    def _draw_screen_content(self):
        pygame.draw.rect(self.screen, SCREEN_BORDER, 
                        (SCREEN_X - 8, SCREEN_Y - 8, SCREEN_WIDTH + 16, SCREEN_HEIGHT + 16))
        pygame.draw.rect(self.screen, SCREEN_BG, 
                        (SCREEN_X, SCREEN_Y, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        if self.current_state == STATE_MENU:
            self._draw_menu()
        elif self.current_state == STATE_TETRIS:
            self.tetris_game.draw()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.draw()
    
    def _draw_menu(self):
        title = self.fonts['title'].render('复古游戏机', True, (255, 221, 136))
        title_rect = title.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + 80))
        self.screen.blit(title, title_rect)
        
        pygame.draw.line(self.screen, (255, 221, 136), 
                        (SCREEN_X + 60, SCREEN_Y + 120), 
                        (SCREEN_X + SCREEN_WIDTH - 60, SCREEN_Y + 120), 2)
        
        for i, item in enumerate(self.menu_items):
            y = SCREEN_Y + 180 + i * 60
            if i == self.selected_menu_item:
                pygame.draw.rect(self.screen, (255, 204, 102), 
                                (SCREEN_X + 40, y - 5, SCREEN_WIDTH - 80, 45), border_radius=5)
                text = self.fonts['large'].render(item, True, (26, 32, 44))
            else:
                text = self.fonts['medium'].render(item, True, (255, 221, 136))
            
            text_rect = text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, y + 15))
            self.screen.blit(text, text_rect)
        
        hint = self.fonts['small'].render('上下选择 | 确认键开始', True, (200, 200, 180))
        hint_rect = hint.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT - 40))
        self.screen.blit(hint, hint_rect)

if __name__ == '__main__':
    console = RetroGameConsole()
    console.run()
