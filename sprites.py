"""游戏精灵类定义模块。

本模块定义了打砖块游戏中的所有精灵类，包括挡板、小球和砖块。
所有精灵类均继承自 pygame.sprite.Sprite，使用 pygame 的碰撞检测机制。
"""

import math
import random

import pygame

import settings


class Paddle(pygame.sprite.Sprite):
    """挡板精灵类。

    玩家控制的挡板，位于屏幕底部，可通过键盘左右移动。
    挡板用于反弹小球，防止小球落底。

    Attributes:
        image: 挡板的 Surface 图像。
        rect: 挡板的矩形位置和尺寸。
        speed: 挡板的移动速度。
    """

    def __init__(self):
        """初始化挡板精灵。"""
        super().__init__()
        self.image = pygame.Surface((settings.PADDLE_WIDTH, settings.PADDLE_HEIGHT))
        self.image.fill(settings.PADDLE_COLOR)
        self.rect = self.image.get_rect()
        self.rect.centerx = settings.SCREEN_WIDTH // 2
        self.rect.bottom = settings.SCREEN_HEIGHT - 20
        self.speed = settings.PADDLE_SPEED

    def update(self):
        """更新挡板位置。

        根据键盘输入移动挡板，并确保挡板不会移出屏幕边界。
        """
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > settings.SCREEN_WIDTH:
            self.rect.right = settings.SCREEN_WIDTH

    def reset(self):
        """重置挡板到初始位置。"""
        self.rect.centerx = settings.SCREEN_WIDTH // 2
        self.rect.bottom = settings.SCREEN_HEIGHT - 20


class Ball(pygame.sprite.Sprite):
    """小球精灵类。

    游戏中的小球，自动发射并在屏幕内反弹。
    与挡板、砖块、墙壁碰撞后会改变运动方向。

    Attributes:
        image: 小球的 Surface 图像。
        rect: 小球的矩形位置和尺寸。
        speed: 小球的速度大小。
        velocity: 小球的速度向量 (vx, vy)。
    """

    def __init__(self):
        """初始化小球精灵。"""
        super().__init__()
        self.image = pygame.Surface((settings.BALL_RADIUS * 2, settings.BALL_RADIUS * 2))
        pygame.draw.circle(
            self.image,
            settings.BALL_COLOR,
            (settings.BALL_RADIUS, settings.BALL_RADIUS),
            settings.BALL_RADIUS
        )
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.speed = settings.BALL_SPEED
        self.velocity = [0, 0]
        self._launch_ball()

    def _launch_ball(self):
        """发射小球。

        将小球放置在挡板上方，并设置初始速度方向。
        初始角度在 -60° 到 -120° 之间随机选择（向上方向）。
        """
        self.rect.centerx = settings.SCREEN_WIDTH // 2
        self.rect.bottom = settings.SCREEN_HEIGHT - 40
        angle = random.uniform(-math.pi / 3, -2 * math.pi / 3)
        self.velocity[0] = self.speed * math.cos(angle)
        self.velocity[1] = self.speed * math.sin(angle)

    def update(self):
        """更新小球位置。

        根据速度向量移动小球，处理与墙壁的碰撞反弹。
        """
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]

        if self.rect.left <= 0:
            self.rect.left = 0
            self.velocity[0] = abs(self.velocity[0])
        if self.rect.right >= settings.SCREEN_WIDTH:
            self.rect.right = settings.SCREEN_WIDTH
            self.velocity[0] = -abs(self.velocity[0])
        if self.rect.top <= 0:
            self.rect.top = 0
            self.velocity[1] = abs(self.velocity[1])

    def bounce_off_paddle(self, paddle):
        """与挡板碰撞后反弹。

        根据小球击中挡板的位置计算反弹角度，实现符合物理直觉的反弹效果。
        击中挡板左侧向左反弹，击中右侧向右反弹。

        Args:
            paddle: 挡板精灵对象。
        """
        relative_x = (self.rect.centerx - paddle.rect.centerx) / (paddle.rect.width / 2)
        relative_x = max(-1, min(1, relative_x))
        angle = relative_x * (math.pi / 3)
        angle = -math.pi / 2 + angle
        speed = math.sqrt(self.velocity[0] ** 2 + self.velocity[1] ** 2)
        self.velocity[0] = speed * math.cos(angle)
        self.velocity[1] = speed * math.sin(angle)
        self.rect.bottom = paddle.rect.top

    def bounce_off_brick(self):
        """与砖块碰撞后反弹。

        垂直方向反转，实现简单的反弹效果。
        """
        self.velocity[1] = -self.velocity[1]

    def reset(self):
        """重置小球到初始状态。"""
        self._launch_ball()

    def is_out_of_bounds(self):
        """检查小球是否落出屏幕底部。

        Returns:
            bool: 如果小球落出屏幕底部返回 True，否则返回 False。
        """
        return self.rect.top > settings.SCREEN_HEIGHT


class Brick(pygame.sprite.Sprite):
    """砖块精灵类。

    游戏中的砖块，被小球击中后会消失并得分。
    不同行的砖块使用不同颜色区分。

    Attributes:
        image: 砖块的 Surface 图像。
        rect: 砖块的矩形位置和尺寸。
        color: 砖块的颜色。
    """

    def __init__(self, row, col):
        """初始化砖块精灵。

        Args:
            row: 砖块所在的行号（从 0 开始）。
            col: 砖块所在的列号（从 0 开始）。
        """
        super().__init__()
        self.color = settings.BRICK_COLORS[row % len(settings.BRICK_COLORS)]
        self.image = pygame.Surface((settings.BRICK_WIDTH, settings.BRICK_HEIGHT))
        self.image.fill(self.color)
        self.rect = self.image.get_rect()
        self.rect.x = settings.BRICK_LEFT_OFFSET + col * (settings.BRICK_WIDTH + settings.BRICK_PADDING)
        self.rect.y = settings.BRICK_TOP_OFFSET + row * (settings.BRICK_HEIGHT + settings.BRICK_PADDING)


BLACK = (0, 0, 0)
