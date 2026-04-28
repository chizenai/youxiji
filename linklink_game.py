# 连连看游戏 - 复古风格
import pygame
import random
from config import *

class LinkLinkGame:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts
        
        self.rows = 8
        self.cols = 8
        self.cell_size = 40
        self.padding = 2
        
        self.board_width = self.cols * (self.cell_size + self.padding)
        self.board_height = self.rows * (self.cell_size + self.padding)
        
        self.board_x = SCREEN_X + (SCREEN_WIDTH - self.board_width) // 2
        self.board_y = SCREEN_Y + (SCREEN_HEIGHT - self.board_height) // 2
        
        self.reset()
        
    def reset(self):
        self.board = [[0] * self.cols for _ in range(self.rows)]
        self.selected = None
        self.score = 0
        self.combo = 0
        self.game_over = False
        self.paused = False
        self.show_hint = False
        self.hint_cells = []
        self.animation_cells = []
        self.animation_progress = 0
        
        self._fill_board()
        
    def start_game(self):
        self.reset()
    
    def _fill_board(self):
        total_cells = self.rows * self.cols
        pairs = total_cells // 2
        
        num_types = min(8, pairs // 2 + 2)
        tiles = []
        
        for i in range(pairs):
            tile_type = (i % num_types) + 1
            tiles.extend([tile_type, tile_type])
        
        random.shuffle(tiles)
        
        for y in range(self.rows):
            for x in range(self.cols):
                if tiles:
                    self.board[y][x] = tiles.pop()
        
        if not self._can_solve():
            self._shuffle_remaining()
    
    def _can_solve(self):
        for y1 in range(self.rows):
            for x1 in range(self.cols):
                if self.board[y1][x1] == 0:
                    continue
                
                for y2 in range(self.rows):
                    for x2 in range(self.cols):
                        if x1 == x2 and y1 == y2:
                            continue
                        if self.board[y2][x2] == 0:
                            continue
                        if self.board[y1][x1] != self.board[y2][x2]:
                            continue
                        
                        if self._can_connect(x1, y1, x2, y2):
                            return True
        return False
    
    def _shuffle_remaining(self):
        remaining = []
        positions = []
        
        for y in range(self.rows):
            for x in range(self.cols):
                if self.board[y][x] != 0:
                    remaining.append(self.board[y][x])
                    positions.append((x, y))
        
        random.shuffle(remaining)
        
        for i, (x, y) in enumerate(positions):
            self.board[y][x] = remaining[i]
        
        if not self._can_solve() and remaining:
            self._shuffle_remaining()
    
    def _can_connect(self, x1, y1, x2, y2):
        if self.board[y1][x1] != self.board[y2][x2]:
            return False
        if x1 == x2 and y1 == y2:
            return False
        
        return (self._check_straight(x1, y1, x2, y2) or
                self._check_one_turn(x1, y1, x2, y2) or
                self._check_two_turn(x1, y1, x2, y2))
    
    def _is_empty(self, x, y):
        if x < 0 or x >= self.cols or y < 0 or y >= self.rows:
            return True
        return self.board[y][x] == 0
    
    def _check_straight(self, x1, y1, x2, y2):
        if x1 != x2 and y1 != y2:
            return False
        
        if x1 == x2:
            min_y, max_y = min(y1, y2), max(y1, y2)
            for y in range(min_y + 1, max_y):
                if not self._is_empty(x1, y):
                    return False
        else:
            min_x, max_x = min(x1, x2), max(x1, x2)
            for x in range(min_x + 1, max_x):
                if not self._is_empty(x, y1):
                    return False
        return True
    
    def _check_one_turn(self, x1, y1, x2, y2):
        if self._is_empty(x2, y1):
            if self._check_straight(x1, y1, x2, y1) and self._check_straight(x2, y1, x2, y2):
                return True
        
        if self._is_empty(x1, y2):
            if self._check_straight(x1, y1, x1, y2) and self._check_straight(x1, y2, x2, y2):
                return True
        
        return False
    
    def _check_two_turn(self, x1, y1, x2, y2):
        for x in range(-1, self.cols + 1):
            if self._is_empty(x, y1) and self._is_empty(x, y2):
                if (self._check_straight(x1, y1, x, y1) and
                    self._check_one_turn(x, y1, x2, y2)):
                    return True
        
        for y in range(-1, self.rows + 1):
            if self._is_empty(x1, y) and self._is_empty(x2, y):
                if (self._check_straight(x1, y1, x1, y) and
                    self._check_one_turn(x1, y, x2, y2)):
                    return True
        
        return False
    
    def _find_first_non_empty(self):
        for y in range(self.rows):
            for x in range(self.cols):
                if self.board[y][x] != 0:
                    return (x, y)
        return None
    
    def move_up(self):
        if self.game_over or self.paused:
            return
        
        if self.selected is None:
            first = self._find_first_non_empty()
            if first:
                self.selected = first
            return
        
        x, y = self.selected
        for new_y in range(y - 1, -1, -1):
            if self.board[new_y][x] != 0:
                self.selected = (x, new_y)
                return
        
        for new_x in range(x - 1, -1, -1):
            for new_y in range(self.rows - 1, -1, -1):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
        
        for new_x in range(self.cols - 1, x, -1):
            for new_y in range(self.rows - 1, -1, -1):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
    
    def move_down(self):
        if self.game_over or self.paused:
            return
        
        if self.selected is None:
            first = self._find_first_non_empty()
            if first:
                self.selected = first
            return
        
        x, y = self.selected
        for new_y in range(y + 1, self.rows):
            if self.board[new_y][x] != 0:
                self.selected = (x, new_y)
                return
        
        for new_x in range(x + 1, self.cols):
            for new_y in range(self.rows):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
        
        for new_x in range(x - 1, -1, -1):
            for new_y in range(self.rows):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
    
    def move_left(self):
        if self.game_over or self.paused:
            return
        
        if self.selected is None:
            first = self._find_first_non_empty()
            if first:
                self.selected = first
            return
        
        x, y = self.selected
        for new_x in range(x - 1, -1, -1):
            if self.board[y][new_x] != 0:
                self.selected = (new_x, y)
                return
        
        for new_y in range(y - 1, -1, -1):
            for new_x in range(self.cols - 1, -1, -1):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
        
        for new_y in range(self.rows - 1, y, -1):
            for new_x in range(self.cols - 1, -1, -1):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
    
    def move_right(self):
        if self.game_over or self.paused:
            return
        
        if self.selected is None:
            first = self._find_first_non_empty()
            if first:
                self.selected = first
            return
        
        x, y = self.selected
        for new_x in range(x + 1, self.cols):
            if self.board[y][new_x] != 0:
                self.selected = (new_x, y)
                return
        
        for new_y in range(y + 1, self.rows):
            for new_x in range(self.cols):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
        
        for new_y in range(y - 1, -1, -1):
            for new_x in range(self.cols):
                if self.board[new_y][new_x] != 0:
                    self.selected = (new_x, new_y)
                    return
    
    def select(self):
        if self.game_over or self.paused:
            return
        
        if self.selected is None:
            for y in range(self.rows):
                for x in range(self.cols):
                    if self.board[y][x] != 0:
                        self.selected = (x, y)
                        return
        
        x, y = self.selected
        if self.board[y][x] == 0:
            return
        
        if self.show_hint:
            self.show_hint = False
            self.hint_cells = []
        
        if hasattr(self, 'first_select') and self.first_select:
            fx, fy = self.first_select
            if fx == x and fy == y:
                self.first_select = None
                return
            
            if self._can_connect(fx, fy, x, y):
                self.combo += 1
                self.score += 100 * self.combo
                self.animation_cells = [(fx, fy), (x, y)]
                self.animation_progress = 0
                self.board[fy][fx] = 0
                self.board[y][x] = 0
                self.first_select = None
                self.selected = None
                
                if self._is_board_empty():
                    self.game_over = True
                elif not self._can_solve():
                    self._shuffle_remaining()
            else:
                self.combo = 0
                self.first_select = (x, y)
        else:
            self.combo = 0
            self.first_select = (x, y)
    
    def _is_board_empty(self):
        for y in range(self.rows):
            for x in range(self.cols):
                if self.board[y][x] != 0:
                    return False
        return True
    
    def update(self):
        if self.animation_cells and self.animation_progress < 30:
            self.animation_progress += 2
    
    def handle_event(self, event):
        pass
    
    def draw(self):
        pygame.draw.rect(self.screen, (20, 25, 35),
                        (self.board_x - 10, self.board_y - 10, 
                         self.board_width + 20, self.board_height + 20), border_radius=5)
        
        for y in range(self.rows):
            for x in range(self.cols):
                cell_x = self.board_x + x * (self.cell_size + self.padding)
                cell_y = self.board_y + y * (self.cell_size + self.padding)
                
                if self.board[y][x] != 0:
                    color = LINK_COLORS[self.board[y][x] - 1]
                    
                    is_animating = (x, y) in self.animation_cells
                    if is_animating:
                        alpha = max(0, 255 - self.animation_progress * 8)
                        scale = 1 - self.animation_progress / 60
                        size = int(self.cell_size * scale)
                        offset = (self.cell_size - size) // 2
                        self._draw_tile(cell_x + offset, cell_y + offset, size, 
                                        color, self.board[y][x], alpha)
                    else:
                        self._draw_tile(cell_x, cell_y, self.cell_size, 
                                        color, self.board[y][x])
                    
                    is_selected = (self.selected and self.selected == (x, y))
                    is_first = (hasattr(self, 'first_select') and 
                               self.first_select and self.first_select == (x, y))
                    
                    if is_selected or is_first:
                        pygame.draw.rect(self.screen, (255, 221, 136),
                                        (cell_x - 2, cell_y - 2, 
                                         self.cell_size + 4, self.cell_size + 4), 3)
                else:
                    pygame.draw.rect(self.screen, (30, 38, 50),
                                    (cell_x, cell_y, self.cell_size, self.cell_size), 
                                    border_radius=3)
        
        if self.show_hint and self.hint_cells:
            for (x, y) in self.hint_cells:
                cell_x = self.board_x + x * (self.cell_size + self.padding)
                cell_y = self.board_y + y * (self.cell_size + self.padding)
                pygame.draw.rect(self.screen, (255, 102, 102),
                                (cell_x - 2, cell_y - 2, 
                                 self.cell_size + 4, self.cell_size + 4), 3)
        
        self._draw_info()
        
        if self.game_over:
            self._draw_game_over()
        elif self.paused:
            self._draw_paused()
    
    def _draw_tile(self, x, y, size, color, value, alpha=255):
        if alpha < 255:
            s = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.rect(s, (*color, alpha), (0, 0, size, size), border_radius=5)
            pygame.draw.rect(s, (min(255, color[0] + 50), min(255, color[1] + 50), 
                                 min(255, color[2] + 50), alpha), 
                            (3, 3, size - 8, size // 3), border_radius=3)
            pygame.draw.rect(s, (max(0, color[0] - 50), max(0, color[1] - 50), 
                                 max(0, color[2] - 50), alpha), 
                            (0, 0, size, size), 2, border_radius=5)
            self.screen.blit(s, (x, y))
        else:
            pygame.draw.rect(self.screen, color, (x, y, size, size), border_radius=5)
            pygame.draw.rect(self.screen, (min(255, color[0] + 50),
                                            min(255, color[1] + 50),
                                            min(255, color[2] + 50)),
                            (x + 3, y + 3, size - 8, size // 3), border_radius=3)
            pygame.draw.rect(self.screen, (max(0, color[0] - 50),
                                            max(0, color[1] - 50),
                                            max(0, color[2] - 50)),
                            (x, y, size, size), 2, border_radius=5)
            
            icon = self._get_icon(value)
            if icon:
                icon_surface = self.fonts['medium'].render(icon, True, (26, 32, 44))
                icon_rect = icon_surface.get_rect(center=(x + size // 2, y + size // 2))
                self.screen.blit(icon_surface, icon_rect)
    
    def _get_icon(self, value):
        icons = ['★', '♥', '♦', '♣', '●', '▲', '■', '◆']
        if 1 <= value <= len(icons):
            return icons[value - 1]
        return str(value)
    
    def _draw_info(self):
        score_text = self.fonts['medium'].render(f'分数: {self.score}', True, (255, 221, 136))
        score_rect = score_text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + 20))
        self.screen.blit(score_text, score_rect)
        
        if self.combo > 1:
            combo_text = self.fonts['medium'].render(f'连击 x{self.combo}', True, (255, 102, 102))
            combo_rect = combo_text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + 50))
            self.screen.blit(combo_text, combo_rect)
        
        hint = self.fonts['small'].render('方向键移动 | 确认键选择 | 返回键退出', True, (150, 150, 140))
        hint_rect = hint.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT - 20))
        self.screen.blit(hint, hint_rect)
    
    def _draw_game_over(self):
        s = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        s.fill((0, 0, 0, 180))
        self.screen.blit(s, (SCREEN_X, SCREEN_Y))
        
        if self._is_board_empty():
            text = self.fonts['large'].render('恭喜通关!', True, (102, 255, 102))
        else:
            text = self.fonts['large'].render('游戏结束', True, (255, 102, 102))
        
        text_rect = text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT // 2 - 40))
        self.screen.blit(text, text_rect)
        
        score_text = self.fonts['medium'].render(f'最终分数: {self.score}', True, (255, 221, 136))
        score_text_rect = score_text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT // 2 + 10))
        self.screen.blit(score_text, score_text_rect)
        
        hint = self.fonts['small'].render('重启键重新开始 | 返回键退出', True, (200, 200, 180))
        hint_rect = hint.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(hint, hint_rect)
    
    def _draw_paused(self):
        s = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        s.fill((0, 0, 0, 150))
        self.screen.blit(s, (SCREEN_X, SCREEN_Y))
        
        text = self.fonts['large'].render('已暂停', True, (255, 221, 136))
        text_rect = text.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT // 2))
        self.screen.blit(text, text_rect)
