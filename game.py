"""游戏状态管理和核心逻辑模块。

本模块负责管理游戏的整体状态，包括更新、渲染、
碰撞检测、计分系统、生命系统等核心游戏逻辑。
窗口和字体初始化由 main.py 负责。
"""

import pygame

import settings
import sprites


class Game:
    """游戏状态管理类。

    负责管理游戏的状态、更新、渲染、事件处理等核心逻辑。
    初始化和主循环由 main.py 负责。

    Attributes:
        screen: 游戏窗口的 Surface（由外部传入）。
        font: 游戏字体（由外部传入）。
        paddle: 挡板精灵。
        ball: 小球精灵。
        bricks: 砖块精灵组。
        all_sprites: 所有精灵组。
        score: 当前得分。
        lives: 剩余生命。
        game_over: 游戏是否结束。
        game_won: 游戏是否胜利。
    """

    def __init__(self, screen, font):
        """初始化游戏状态。

        Args:
            screen: 游戏窗口的 Surface。
            font: 游戏字体。
        """
        self.screen = screen
        self.font = font

        self.paddle = sprites.Paddle()
        self.ball = sprites.Ball()
        self.bricks = pygame.sprite.Group()
        self._create_bricks()

        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.paddle)
        self.all_sprites.add(self.ball)
        self.all_sprites.add(self.bricks)

        self.score = 0
        self.lives = settings.INITIAL_LIVES
        self.game_over = False
        self.game_won = False

    def _create_bricks(self):
        """创建砖块矩阵。

        根据配置的行列数创建砖块精灵，并添加到砖块精灵组。
        """
        for row in range(settings.BRICK_ROWS):
            for col in range(settings.BRICK_COLS):
                brick = sprites.Brick(row, col)
                self.bricks.add(brick)

    def handle_events(self):
        """处理游戏事件。

        处理键盘事件和窗口关闭事件。
        按 R 键可重新开始游戏。

        Returns:
            bool: 如果游戏继续运行返回 True，如果退出返回 False。
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self._reset_game()
                if event.key == pygame.K_ESCAPE:
                    return False
        return True

    def update(self):
        """更新游戏状态。

        更新所有精灵位置，处理碰撞检测，检查游戏结束条件。
        """
        if self.game_over or self.game_won:
            return

        self.all_sprites.update()

        if pygame.sprite.collide_rect(self.ball, self.paddle):
            self.ball.bounce_off_paddle(self.paddle)

        brick_hit_list = pygame.sprite.spritecollide(self.ball, self.bricks, True)
        for brick in brick_hit_list:
            self.ball.bounce_off_brick()
            self.score += settings.SCORE_PER_BRICK

        if len(self.bricks) == 0:
            self.game_won = True

        if self.ball.is_out_of_bounds():
            self.lives -= 1
            if self.lives <= 0:
                self.game_over = True
            else:
                self.ball.reset()
                self.paddle.reset()

    def render(self):
        """渲染游戏画面。

        清空屏幕，绘制所有精灵，显示得分和生命，
        显示游戏结束或胜利信息。
        """
        self.screen.fill(settings.BLACK)
        self.all_sprites.draw(self.screen)

        score_text = self.font.render(f"Score: {self.score}", True, settings.WHITE)
        self.screen.blit(score_text, (10, 10))

        lives_text = self.font.render(f"Lives: {self.lives}", True, settings.WHITE)
        self.screen.blit(lives_text, (settings.SCREEN_WIDTH - lives_text.get_width() - 10, 10))

        if self.game_over:
            self._show_message("Game Over", settings.RED)
        elif self.game_won:
            self._show_message("You Win!", settings.GREEN)

        pygame.display.flip()

    def _show_message(self, message, color):
        """在屏幕中央显示消息。

        Args:
            message: 要显示的消息文本。
            color: 消息的颜色。
        """
        text = self.font.render(message, True, color)
        text_rect = text.get_rect(center=(settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2))
        self.screen.blit(text, text_rect)

        restart_text = self.font.render("Press R to Restart", True, settings.WHITE)
        restart_rect = restart_text.get_rect(center=(settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)

    def _reset_game(self):
        """重置游戏到初始状态。"""
        self.bricks.empty()
        self._create_bricks()

        self.paddle.reset()
        self.ball.reset()

        self.all_sprites.empty()
        self.all_sprites.add(self.paddle)
        self.all_sprites.add(self.ball)
        self.all_sprites.add(self.bricks)

        self.score = 0
        self.lives = settings.INITIAL_LIVES
        self.game_over = False
        self.game_won = False
