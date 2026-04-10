"""
Breakout Game - Game Module

游戏状态管理和核心逻辑，包括精灵管理、碰撞检测和游戏规则。
"""

import pygame
import settings
from sprites import Ball, Paddle, Brick


class GameState:
    """游戏状态枚举类。"""
    PLAYING = 0
    GAME_OVER = 1
    WIN = 2


class Game:
    """
    游戏逻辑类，管理游戏状态、精灵和核心玩法逻辑。

    Attributes:
        screen: Pygame屏幕表面（由外部传入）
        running: 游戏是否正在运行
        state: 当前游戏状态
        score: 当前得分
        lives: 剩余生命数
        all_sprites: 所有精灵的组
        bricks: 砖块精灵组
        paddle: 挡板对象
        ball: 小球对象
    """

    def __init__(self, screen):
        """
        初始化游戏逻辑。

        Args:
            screen: Pygame屏幕表面
        """
        self.screen = screen
        self.running = True
        self.reset_game()

    def reset_game(self):
        """
        重置游戏到初始状态。
        创建所有精灵，重置分数和生命。
        """
        self.state = GameState.PLAYING
        self.score = 0
        self.lives = settings.INITIAL_LIVES

        # 创建精灵组
        self.all_sprites = pygame.sprite.Group()
        self.bricks = pygame.sprite.Group()

        # 创建挡板
        self.paddle = Paddle()
        self.all_sprites.add(self.paddle)

        # 创建小球并立即发射
        self.ball = Ball()
        self.ball.launch()
        self.all_sprites.add(self.ball)

        # 创建砖块
        self._create_bricks()

    def _create_bricks(self):
        """
        创建砖块矩阵。
        5行x8列，不同行使用不同颜色。
        """
        for row in range(settings.BRICK_ROWS):
            for col in range(settings.BRICK_COLS):
                x = settings.BRICK_OFFSET_LEFT + col * (
                    settings.BRICK_WIDTH + settings.BRICK_PADDING
                )
                y = settings.BRICK_OFFSET_TOP + row * (
                    settings.BRICK_HEIGHT + settings.BRICK_PADDING
                )
                color = settings.BRICK_COLORS[row]
                brick = Brick(x, y, color, row)
                self.bricks.add(brick)
                self.all_sprites.add(brick)

    def handle_events(self):
        """
        处理游戏事件，包括键盘输入和窗口关闭。

        Returns:
            bool: 如果游戏应该继续运行返回True，否则返回False
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return False

            if event.type == pygame.KEYDOWN:
                # R键重新开始
                if event.key == pygame.K_r:
                    self.reset_game()

        # 处理持续按键（挡板移动）
        if self.state == GameState.PLAYING:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.paddle.move_left()
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.paddle.move_right()

        return True

    def update(self):
        """
        更新游戏逻辑，包括精灵更新和碰撞检测。
        """
        if self.state != GameState.PLAYING:
            return

        # 更新所有精灵
        self.all_sprites.update()

        # 小球与挡板碰撞检测
        if pygame.sprite.collide_rect(self.ball, self.paddle):
            if self.ball.velocity_y > 0:
                self.ball.bounce_off_paddle(self.paddle)

        # 小球与砖块碰撞检测
        hit_bricks = pygame.sprite.spritecollide(self.ball, self.bricks, True)
        if hit_bricks:
            for brick in hit_bricks:
                self.score += brick.get_points()
            if hit_bricks:
                self.ball.bounce_off_brick(hit_bricks[0])
            self.ball.increase_speed()

        # 检查胜利条件
        if len(self.bricks) == 0:
            self.state = GameState.WIN
            return

        # 检查小球是否掉落
        if self.ball.is_out():
            self.lives -= 1
            if self.lives <= 0:
                self.state = GameState.GAME_OVER
            else:
                self.ball.reset()
                self.ball.launch()
                self.paddle.reset_position()

    def draw(self):
        """
        渲染游戏画面。
        """
        self.screen.fill(settings.COLOR_BLACK)
        self.all_sprites.draw(self.screen)
        self._draw_score()
        self._draw_lives()

        if self.state == GameState.GAME_OVER:
            self._draw_message("Game Over", settings.COLOR_RED)
        elif self.state == GameState.WIN:
            self._draw_message("You Win", settings.COLOR_GREEN)

        pygame.display.flip()

    def _draw_score(self):
        """在屏幕顶部绘制当前分数。"""
        score_text = settings.SCORE_FONT.render(
            f"Score: {self.score}", True, settings.COLOR_WHITE
        )
        score_rect = score_text.get_rect()
        score_rect.centerx = settings.SCREEN_WIDTH // 2
        score_rect.top = 10
        self.screen.blit(score_text, score_rect)

    def _draw_lives(self):
        """在屏幕右上角绘制剩余生命数。"""
        lives_text = settings.SCORE_FONT.render(
            f"Lives: {self.lives}", True, settings.COLOR_WHITE
        )
        lives_rect = lives_text.get_rect()
        lives_rect.right = settings.SCREEN_WIDTH - 20
        lives_rect.top = 10
        self.screen.blit(lives_text, lives_rect)

    def _draw_message(self, message, color):
        """
        在屏幕中央绘制游戏结束或胜利信息。

        Args:
            message: 要显示的消息文本
            color: 文本颜色
        """
        overlay = pygame.Surface(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )
        overlay.set_alpha(180)
        overlay.fill(settings.COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))

        text = settings.MESSAGE_FONT.render(message, True, color)
        text_rect = text.get_rect()
        text_rect.center = (
            settings.SCREEN_WIDTH // 2,
            settings.SCREEN_HEIGHT // 2 - 30
        )
        self.screen.blit(text, text_rect)

        hint = settings.SCORE_FONT.render(
            "Press R to restart", True, settings.COLOR_WHITE
        )
        hint_rect = hint.get_rect()
        hint_rect.center = (
            settings.SCREEN_WIDTH // 2,
            settings.SCREEN_HEIGHT // 2 + 30
        )
        self.screen.blit(hint, hint_rect)
