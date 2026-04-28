# 俄罗斯方块游戏 - 复古风格
import pygame
import random
from config import *

class Tetromino:
    # 方块形状定义
    SHAPES = [
        [],
        [[1, 1, 1, 1]],
        [[2, 0, 0], [2, 2, 2]],
        [[0, 0, 3], [3, 3, 3]],
        [[4, 4], [4, 4]],
        [[0, 5, 5], [5, 5, 0]],
        [[0, 6, 0], [6, 6, 6]],
        [[7, 7, 0], [0, 7, 7]]
    ]
    
    def __init__(self, shape=None):
        if shape is None:
            self.shape_idx = random.randint(1, 7)
        else:
            self.shape_idx = shape
        self.shape = [row[:] for row in self.SHAPES[self.shape_idx]]
        self.color = TETRIS_COLORS[self.shape_idx]
        self.x = 4
        self.y = 0
    
    def rotate(self):
        rows = len(self.shape)
        cols = len(self.shape[0])
        new_shape = [[0] * rows for _ in range(cols)]
        for i in range(rows):
            for j in range(cols):
                new_shape[j][rows - 1 - i] = self.shape[i][j]
        self.shape = new_shape
    
    def get_positions(self):
        positions = []
        for i, row in enumerate(self.shape):
            for j, cell in enumerate(row):
                if cell != 0:
                    positions.append((self.x + j, self.y + i))
        return positions

class TetrisGame:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts
        
        self.cols = 10
        self.rows = 20
        self.cell_size = 18
        
        self.board_width = self.cols * self.cell_size
        self.board_height = self.rows * self.cell_size
        
        self.board_x = SCREEN_X + (SCREEN_WIDTH - self.board_width - 80) // 2
        self.board_y = SCREEN_Y + (SCREEN_HEIGHT - self.board_height) // 2
        
        self.next_x = self.board_x + self.board_width + 20
        self.next_y = self.board_y + 30
        
        self.reset()
        
    def reset(self):
        self.board = [[0] * self.cols for _ in range(self.rows)]
        self.score = 0
        self.lines_cleared = 0
        self.level = 1
        self.game_over = False
        self.paused = False
        
        self.current_piece = Tetromino()
        self.next_piece = Tetromino()
        
        self.drop_time = 0
        self.drop_speed = 1000
    
    def start_game(self):
        self.reset()
    
    def update(self):
        if self.game_over or self.paused:
            return
        
        current_time = pygame.time.get_ticks()
        if current_time - self.drop_time > self.drop_speed:
            self._drop()
            self.drop_time = current_time
    
    def _drop(self):
        if not self._check_collision(self.current_piece.x, self.current_piece.y + 1):
            self.current_piece.y += 1
        else:
            self._lock_piece()
    
    def _check_collision(self, new_x, new_y, shape=None):
        if shape is None:
            shape = self.current_piece.shape
        
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell != 0:
                    board_x = new_x + j
                    board_y = new_y + i
                    
                    if board_x < 0 or board_x >= self.cols:
                        return True
                    if board_y >= self.rows:
                        return True
                    if board_y >= 0 and self.board[board_y][board_x] != 0:
                        return True
        return False
    
    def _lock_piece(self):
        for x, y in self.current_piece.get_positions():
            if y >= 0:
                self.board[y][x] = self.current_piece.shape_idx
        
        self._clear_lines()
        
        self.current_piece = self.next_piece
        self.next_piece = Tetromino()
        
        if self._check_collision(self.current_piece.x, self.current_piece.y):
            self.game_over = True
    
    def _clear_lines(self):
        lines_to_clear = []
        for y in range(self.rows):
            if all(cell != 0 for cell in self.board[y]):
                lines_to_clear.append(y)
        
        if lines_to_clear:
            self.lines_cleared += len(lines_to_clear)
            self.score += [0, 100, 300, 500, 800][len(lines_to_clear)] * self.level
            self.level = 1 + self.lines_cleared // 10
            self.drop_speed = max(100, 1000 - (self.level - 1) * 100)
            
            for line in lines_to_clear:
                self.board.pop(line)
                self.board.insert(0, [0] * self.cols)
    
    def move_left(self):
        if self.game_over or self.paused:
            return
        if not self._check_collision(self.current_piece.x - 1, self.current_piece.y):
            self.current_piece.x -= 1
    
    def move_right(self):
        if self.game_over or self.paused:
            return
        if not self._check_collision(self.current_piece.x + 1, self.current_piece.y):
            self.current_piece.x += 1
    
    def move_down(self):
        if self.game_over or self.paused:
            return
        if not self._check_collision(self.current_piece.x, self.current_piece.y + 1):
            self.current_piece.y += 1
            self.score += 1
    
    def rotate(self):
        if self.game_over or self.paused:
            return
        
        original_shape = [row[:] for row in self.current_piece.shape]
        self.current_piece.rotate()
        
        kicks = [0, -1, 1, -2, 2]
        for kick in kicks:
            if not self._check_collision(self.current_piece.x + kick, self.current_piece.y):
                self.current_piece.x += kick
                return
        
        self.current_piece.shape = original_shape
    
    def _hard_drop(self):
        if self.game_over or self.paused:
            return
        while not self._check_collision(self.current_piece.x, self.current_piece.y + 1):
            self.current_piece.y += 1
            self.score += 2
        self._lock_piece()
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                self.paused = not self.paused
            elif event.key == pygame.K_SPACE:
                self._hard_drop()
    
    def draw(self):
        # 绘制游戏区域背景
        pygame.draw.rect(self.screen, (20, 25, 35),
                        (self.board_x - 5, self.board_y - 5, 
                         self.board_width + 10, self.board_height + 10))
        
        # 绘制网格
        for y in range(self.rows):
            for x in range(self.cols):
                cell_x = self.board_x + x * self.cell_size
                cell_y = self.board_y + y * self.cell_size
                
                if self.board[y][x] != 0:
                    color = TETRIS_COLORS[self.board[y][x]]
                    self._draw_cell(cell_x, cell_y, color)
                else:
                    pygame.draw.rect(self.screen, (30, 38, 50),
                                    (cell_x + 1, cell_y + 1, 
                                     self.cell_size - 2, self.cell_size - 2))
        
        # 绘制当前方块
        if not self.game_over:
            for x, y in self.current_piece.get_positions():
                if y >= 0:
                    cell_x = self.board_x + x * self.cell_size
                    cell_y = self.board_y + y * self.cell_size
                    self._draw_cell(cell_x, cell_y, self.current_piece.color)
            
            # 绘制幽灵方块
            ghost_y = self.current_piece.y
            while not self._check_collision(self.current_piece.x, ghost_y + 1):
                ghost_y += 1
            
            for x, y in self.current_piece.get_positions():
                if y >= 0:
                    actual_y = ghost_y + (y - self.current_piece.y)
                    cell_x = self.board_x + x * self.cell_size
                    cell_y = self.board_y + actual_y * self.cell_size
                    self._draw_ghost_cell(cell_x, cell_y, self.current_piece.color)
        
        # 绘制下一个方块
        self._draw_next_piece()
        
        # 绘制分数和等级
        self._draw_info()
        
        # 绘制游戏结束或暂停
        if self.game_over:
            self._draw_game_over()
        elif self.paused:
            self._draw_paused()
    
    def _draw_cell(self, x, y, color):
        # 主体
        pygame.draw.rect(self.screen, color,
                        (x + 1, y + 1, self.cell_size - 2, self.cell_size - 2))
        # 高光
        pygame.draw.rect(self.screen, (min(255, color[0] + 50),
                                        min(255, color[1] + 50),
                                        min(255, color[2] + 50)),
                        (x + 3, y + 3, self.cell_size - 8, self.cell_size - 8))
        # 边框
        pygame.draw.rect(self.screen, (max(0, color[0] - 50),
                                        max(0, color[1] - 50),
                                        max(0, color[2] - 50)),
                        (x + 1, y + 1, self.cell_size - 2, self.cell_size - 2), 2)
    
    def _draw_ghost_cell(self, x, y, color):
        s = pygame.Surface((self.cell_size - 2, self.cell_size - 2), pygame.SRCALPHA)
        s.fill((color[0], color[1], color[2], 80))
        self.screen.blit(s, (x + 1, y + 1))
        pygame.draw.rect(self.screen, (color[0], color[1], color[2], 120),
                        (x + 1, y + 1, self.cell_size - 2, self.cell_size - 2), 2)
    
    def _draw_next_piece(self):
        # 背景
        pygame.draw.rect(self.screen, (30, 38, 50),
                        (self.next_x - 5, self.next_y - 35, 70, 100), border_radius=5)
        
        title = self.fonts['small'].render('下一个', True, (200, 200, 180))
        title_rect = title.get_rect(center=(self.next_x + 30, self.next_y - 20))
        self.screen.blit(title, title_rect)
        
        # 绘制方块
        cell_size = 15
        shape = self.next_piece.shape
        color = self.next_piece.color
        
        offset_x = self.next_x + (70 - len(shape[0]) * cell_size) // 2
        offset_y = self.next_y + (80 - len(shape) * cell_size) // 2
        
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell != 0:
                    x = offset_x + j * cell_size
                    y = offset_y + i * cell_size
                    pygame.draw.rect(self.screen, color,
                                    (x + 1, y + 1, cell_size - 2, cell_size - 2))
                    pygame.draw.rect(self.screen, (min(255, color[0] + 50),
                                                    min(255, color[1] + 50),
                                                    min(255, color[2] + 50)),
                                    (x + 3, y + 3, cell_size - 6, cell_size - 6))
    
    def _draw_info(self):
        info_x = self.next_x
        info_y = self.next_y + 80
        
        # 分数
        pygame.draw.rect(self.screen, (30, 38, 50),
                        (info_x - 5, info_y, 70, 80), border_radius=5)
        
        score_title = self.fonts['small'].render('分数', True, (200, 200, 180))
        score_title_rect = score_title.get_rect(center=(info_x + 30, info_y + 15))
        self.screen.blit(score_title, score_title_rect)
        
        score_text = self.fonts['medium'].render(str(self.score), True, (255, 221, 136))
        score_text_rect = score_text.get_rect(center=(info_x + 30, info_y + 45))
        self.screen.blit(score_text, score_text_rect)
        
        # 等级
        level_text = self.fonts['small'].render(f'等级: {self.level}', True, (200, 200, 180))
        level_text_rect = level_text.get_rect(center=(info_x + 30, info_y + 70))
        self.screen.blit(level_text, level_text_rect)
        
        # 操作提示
        hint = self.fonts['small'].render('返回键退出', True, (150, 150, 140))
        hint_rect = hint.get_rect(center=(SCREEN_X + SCREEN_WIDTH // 2, SCREEN_Y + SCREEN_HEIGHT - 20))
        self.screen.blit(hint, hint_rect)
    
    def _draw_game_over(self):
        # 遮罩
        s = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        s.fill((0, 0, 0, 180))
        self.screen.blit(s, (SCREEN_X, SCREEN_Y))
        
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
