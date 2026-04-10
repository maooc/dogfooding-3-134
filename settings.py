"""
Breakout Game - Settings Module

包含游戏的所有常量配置，如窗口尺寸、颜色、速度等。
"""

import pygame

# 窗口设置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Breakout Game"
FPS = 60

# 颜色定义 (RGB)
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (255, 0, 0)
COLOR_ORANGE = (255, 165, 0)
COLOR_YELLOW = (255, 255, 0)
COLOR_GREEN = (0, 255, 0)
COLOR_BLUE = (0, 0, 255)
COLOR_PURPLE = (128, 0, 128)
COLOR_GRAY = (128, 128, 128)

# 砖块颜色（从上到下）
BRICK_COLORS = [
    COLOR_RED,
    COLOR_ORANGE,
    COLOR_YELLOW,
    COLOR_GREEN,
    COLOR_BLUE
]

# 挡板设置
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 15
PADDLE_SPEED = 8
PADDLE_Y_OFFSET = 50  # 距离底部的偏移

# 小球设置
BALL_SIZE = 16
BALL_SPEED = 5
BALL_SPEED_INCREMENT = 0.2  # 每次击中砖块增加的速度

# 砖块设置
BRICK_ROWS = 5
BRICK_COLS = 8
BRICK_WIDTH = 75
BRICK_HEIGHT = 30
BRICK_PADDING = 5
BRICK_OFFSET_TOP = 60
BRICK_OFFSET_LEFT = 35

# 游戏设置
INITIAL_LIVES = 3
SCORE_FONT_SIZE = 36
MESSAGE_FONT_SIZE = 48

# 字体
SCORE_FONT = None  # 将在初始化时设置
MESSAGE_FONT = None

def init_fonts():
    """初始化游戏字体。"""
    global SCORE_FONT, MESSAGE_FONT
    pygame.font.init()
    SCORE_FONT = pygame.font.SysFont("arial", SCORE_FONT_SIZE)
    MESSAGE_FONT = pygame.font.SysFont("arial", MESSAGE_FONT_SIZE, bold=True)
