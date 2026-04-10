"""打砖块游戏程序入口。

本模块是游戏的入口点，负责初始化 Pygame、窗口、字体和主循环。
直接运行此文件即可开始游戏。

使用方法:
    python main.py

控制方式:
    - 左/右方向键 或 A/D 键: 移动挡板
    - R 键: 重新开始游戏
    - ESC 键: 退出游戏
"""

import pygame

from game import Game
import settings


def main():
    """程序主入口函数。

    初始化 Pygame、窗口、字体，创建游戏实例并运行游戏主循环。
    """
    pygame.init()

    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption(settings.SCREEN_TITLE)
    font = pygame.font.SysFont(settings.FONT_NAME, settings.FONT_SIZE)

    game = Game(screen, font)
    clock = pygame.time.Clock()

    running = True
    while running:
        clock.tick(settings.FPS)
        running = game.handle_events()
        game.update()
        game.render()

    pygame.quit()


if __name__ == "__main__":
    main()
