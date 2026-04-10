"""
Breakout Game - Main Entry Point

打砖块游戏程序入口，负责初始化Pygame和运行主循环。

使用方法:
    python main.py

控制说明:
    - A / 左方向键: 向左移动挡板
    - D / 右方向键: 向右移动挡板
    - R: 重新开始游戏
"""

import sys
import pygame
import settings
from game import Game


def main():
    """
    游戏主函数，初始化Pygame并运行主循环。
    """
    # 初始化Pygame
    pygame.init()
    settings.init_fonts()

    # 创建游戏窗口
    screen = pygame.display.set_mode(
        (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
    )
    pygame.display.set_caption(settings.SCREEN_TITLE)

    # 创建游戏时钟
    clock = pygame.time.Clock()

    # 创建游戏实例
    game = Game(screen)

    try:
        while game.running:
            game.handle_events()
            game.update()
            game.draw()
            clock.tick(settings.FPS)

        print(f"Game finished! Final score: {game.score}")
    except Exception as e:
        print(f"Error occurred: {e}")
        sys.exit(1)
    finally:
        pygame.quit()

    sys.exit(0)


if __name__ == "__main__":
    main()
