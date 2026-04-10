import pygame
from game import Game, GameState
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE,
    FPS, FONT_SIZE, FONT_COLOR, BACKGROUND_COLOR
)


def main():
    """
    游戏主函数。

    负责初始化pygame、创建游戏实例、运行主循环、处理输入、更新游戏状态和渲染画面。
    """
    pygame.init()
    pygame.font.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(SCREEN_TITLE)
    clock = pygame.time.Clock()

    font = pygame.font.Font(None, FONT_SIZE)
    game = Game()
    running = True

    while running:
        screen.fill(BACKGROUND_COLOR)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_input(event)

        game.update()

        game.all_sprites.draw(screen)
        _draw_hud(screen, font, game.score, game.lives)
        _draw_game_state(screen, font, game.state)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


def _draw_hud(screen, font, score, lives):
    """
    绘制顶部抬头显示（分数和生命）。

    参数:
        screen: pygame显示表面
        font: 字体对象
        score: 当前分数
        lives: 剩余生命数
    """
    score_text = font.render(f"Score: {score}", True, FONT_COLOR)
    lives_text = font.render(f"Lives: {lives}", True, FONT_COLOR)
    screen.blit(score_text, (20, 10))
    screen.blit(lives_text, (SCREEN_WIDTH - lives_text.get_width() - 20, 10))


def _draw_game_state(screen, font, state):
    """
    绘制游戏状态文本（游戏结束或胜利）。

    参数:
        screen: pygame显示表面
        font: 字体对象
        state: 游戏状态
    """
    if state == GameState.GAME_OVER:
        _draw_centered_text(screen, font, "GAME OVER - Press R to Restart", (231, 76, 60))
    elif state == GameState.WIN:
        _draw_centered_text(screen, font, "YOU WIN! - Press R to Restart", (46, 204, 113))


def _draw_centered_text(screen, font, text, color):
    """
    在屏幕中央绘制文本。

    参数:
        screen: pygame显示表面
        font: 字体对象
        text: 要绘制的文本
        color: 文本颜色RGB元组
    """
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    screen.blit(text_surface, text_rect)


if __name__ == "__main__":
    main()
