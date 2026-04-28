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
        self.fonts = self._load_fonts()
        
        self.console_ui = ConsoleUI(self.screen, self.fonts)
        
        self.current_state = STATE_MENU
        self.running = True
        
        self.tetris_game = TetrisGame(self.screen, self.fonts)
        self.linklink_game = LinkLinkGame(self.screen, self.fonts)
        
        self.menu_items = ['俄罗斯方块', '连连看']
        self.selected_menu_item = 0
        
        self._init_key_repeat()
    
    def _init_key_repeat(self):
        pygame.key.set_repeat(200, 50)
    
    def _load_fonts(self):
        fonts = {}
        
        chinese_fonts = [
            'simhei',
            'SimHei',
            'microsoftyahei',
            'Microsoft YaHei',
            'msyh',
            'simsun',
            'SimSun',
            'simkai',
            'SimKai',
            'STKaiti',
            'kaiti',
            'fangsong',
            'youyuan',
            'notosanscjksc',
            'notosanscjk',
            'wenquanyizenhei',
            'wqyzenhei',
            'wqy-microhei',
            'droidsansfallback',
            'arialunicode',
            'arialunicodems'
        ]
        
        font_loaded = False
        used_font_name = None
        
        for font_name in chinese_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 24)
                test_text = test_font.render('测试', True, (255, 255, 255))
                fonts['small'] = pygame.font.SysFont(font_name, FONT_SIZE_SMALL)
                fonts['medium'] = pygame.font.SysFont(font_name, FONT_SIZE_MEDIUM)
                fonts['large'] = pygame.font.SysFont(font_name, FONT_SIZE_LARGE)
                fonts['title'] = pygame.font.SysFont(font_name, FONT_SIZE_TITLE)
                font_loaded = True
                used_font_name = font_name
                break
            except:
                continue
        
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
                            test_font = pygame.font.SysFont(font_name, 24)
                            fonts['small'] = pygame.font.SysFont(font_name, FONT_SIZE_SMALL)
                            fonts['medium'] = pygame.font.SysFont(font_name, FONT_SIZE_MEDIUM)
                            fonts['large'] = pygame.font.SysFont(font_name, FONT_SIZE_LARGE)
                            fonts['title'] = pygame.font.SysFont(font_name, FONT_SIZE_TITLE)
                            font_loaded = True
                            used_font_name = font_name
                            break
                        except:
                            continue
            except:
                pass
        
        if not font_loaded:
            try:
                font_paths = [
                    'C:/Windows/Fonts/simhei.ttf',
                    'C:/Windows/Fonts/msyh.ttc',
                    'C:/Windows/Fonts/simsun.ttc',
                    'C:/Windows/Fonts/simkai.ttf',
                    '/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf',
                    '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
                    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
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
                            break
                        except:
                            continue
            except:
                pass
        
        if not font_loaded:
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
