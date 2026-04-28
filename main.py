# 复古游戏机 - 主程序
import pygame
import sys
from config import *
from console_ui import ConsoleUI
from game_controller import GameController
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
        self.game_controller = GameController()
        
        self.current_state = STATE_MENU
        self.running = True
        
        self.tetris_game = TetrisGame(self.screen, self.fonts)
        self.linklink_game = LinkLinkGame(self.screen, self.fonts)
        
        self.menu_items = ['俄罗斯方块', '连连看']
        self.selected_menu_item = 0
        
    def _load_fonts(self):
        fonts = {}
        chinese_fonts = ['simhei', 'microsoftyahei', 'msyh', 'simsun', 'simkai', 'kaiti']
        font_loaded = False
        
        for font_name in chinese_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, FONT_SIZE_SMALL)
                if test_font:
                    fonts['small'] = pygame.font.SysFont(font_name, FONT_SIZE_SMALL)
                    fonts['medium'] = pygame.font.SysFont(font_name, FONT_SIZE_MEDIUM)
                    fonts['large'] = pygame.font.SysFont(font_name, FONT_SIZE_LARGE)
                    fonts['title'] = pygame.font.SysFont(font_name, FONT_SIZE_TITLE)
                    font_loaded = True
                    break
            except:
                continue
        
        if not font_loaded:
            try:
                fonts['small'] = pygame.font.Font(None, FONT_SIZE_SMALL)
                fonts['medium'] = pygame.font.Font(None, FONT_SIZE_MEDIUM)
                fonts['large'] = pygame.font.Font(None, FONT_SIZE_LARGE)
                fonts['title'] = pygame.font.Font(None, FONT_SIZE_TITLE)
            except:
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
            
            actions = self.game_controller.handle_event(event)
            self._process_actions(actions)
            
            clicked_buttons = self.console_ui.handle_event(event)
            if clicked_buttons:
                button_actions = self._convert_buttons_to_actions(clicked_buttons)
                self._process_actions(button_actions)
            
            if self.current_state == STATE_TETRIS:
                self.tetris_game.handle_event(event)
            elif self.current_state == STATE_LINKLINK:
                self.linklink_game.handle_event(event)
    
    def _convert_buttons_to_actions(self, clicked_buttons):
        actions = []
        button_mapping = {
            'up': 'up',
            'down': 'down',
            'left': 'left',
            'right': 'right',
            'a': 'confirm',
            'b': 'back',
            'return': 'back',
            'restart': 'restart'
        }
        
        for btn in clicked_buttons:
            if btn in button_mapping:
                actions.append(button_mapping[btn])
        
        return actions
    
    def _process_actions(self, actions):
        for action in actions:
            if action == 'up':
                self._handle_up()
            elif action == 'down':
                self._handle_down()
            elif action == 'left':
                self._handle_left()
            elif action == 'right':
                self._handle_right()
            elif action == 'confirm':
                self._handle_confirm()
            elif action == 'back':
                self._handle_back()
            elif action == 'restart':
                self._handle_restart()
    
    def _handle_up(self):
        if self.current_state == STATE_MENU:
            self.selected_menu_item = (self.selected_menu_item - 1) % len(self.menu_items)
        elif self.current_state == STATE_TETRIS:
            self.tetris_game.rotate()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.move_up()
    
    def _handle_down(self):
        if self.current_state == STATE_MENU:
            self.selected_menu_item = (self.selected_menu_item + 1) % len(self.menu_items)
        elif self.current_state == STATE_TETRIS:
            self.tetris_game.move_down()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.move_down()
    
    def _handle_left(self):
        if self.current_state == STATE_TETRIS:
            self.tetris_game.move_left()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.move_left()
    
    def _handle_right(self):
        if self.current_state == STATE_TETRIS:
            self.tetris_game.move_right()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.move_right()
    
    def _handle_confirm(self):
        if self.current_state == STATE_MENU:
            if self.selected_menu_item == 0:
                self.current_state = STATE_TETRIS
                self.tetris_game.start_game()
            elif self.selected_menu_item == 1:
                self.current_state = STATE_LINKLINK
                self.linklink_game.start_game()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.select()
    
    def _handle_back(self):
        if self.current_state in [STATE_TETRIS, STATE_LINKLINK]:
            self.current_state = STATE_MENU
    
    def _handle_restart(self):
        if self.current_state == STATE_TETRIS:
            self.tetris_game.start_game()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.start_game()
    
    def _update(self):
        if self.current_state == STATE_TETRIS:
            self.tetris_game.update()
        elif self.current_state == STATE_LINKLINK:
            self.linklink_game.update()
    
    def _render(self):
        self.screen.fill(CONSOLE_COLOR)
        
        # 绘制游戏机外壳
        self.console_ui.draw_console()
        
        # 绘制屏幕内容
        self._draw_screen_content()
        
        # 绘制按钮
        self.console_ui.draw_buttons()
        
        pygame.display.flip()
    
    def _draw_screen_content(self):
        # 绘制屏幕背景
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
        # 标题
        title = self.fonts['title'].render('复古游戏机', True, (255, 221, 136))
        title_rect = title.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + 80))
        self.screen.blit(title, title_rect)
        
        # 装饰线
        pygame.draw.line(self.screen, (255, 221, 136), 
                        (SCREEN_X + 60, SCREEN_Y + 120), 
                        (SCREEN_X + SCREEN_WIDTH - 60, SCREEN_Y + 120), 2)
        
        # 菜单选项
        for i, item in enumerate(self.menu_items):
            y = SCREEN_Y + 180 + i * 60
            if i == self.selected_menu_item:
                # 选中状态
                pygame.draw.rect(self.screen, (255, 204, 102), 
                                (SCREEN_X + 40, y - 5, SCREEN_WIDTH - 80, 45), border_radius=5)
                text = self.fonts['large'].render(item, True, (26, 32, 44))
            else:
                text = self.fonts['medium'].render(item, True, (255, 221, 136))
            
            text_rect = text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, y + 15))
            self.screen.blit(text, text_rect)
        
        # 提示文字
        hint = self.fonts['small'].render('上下选择 | 确认键开始', True, (200, 200, 180))
        hint_rect = hint.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT - 40))
        self.screen.blit(hint, hint_rect)

if __name__ == '__main__':
    console = RetroGameConsole()
    console.run()
