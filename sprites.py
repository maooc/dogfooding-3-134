import pygame
import random
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    PADDLE_WIDTH, PADDLE_HEIGHT, PADDLE_SPEED, PADDLE_COLOR,
    BALL_SIZE, BALL_SPEED_X, BALL_SPEED_Y, BALL_COLOR,
    BRICK_WIDTH, BRICK_HEIGHT
)


class Paddle(pygame.sprite.Sprite):
    """
    挡板精灵类，控制左右移动。

    属性:
        image: 挡板表面
        rect: 挡板矩形
        speed_x: 水平移动速度
    """

    def __init__(self):
        """初始化挡板，设置底部居中的初始位置。"""
        super().__init__()
        self.image = pygame.Surface((PADDLE_WIDTH, PADDLE_HEIGHT))
        self.image.fill(PADDLE_COLOR)
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed_x = PADDLE_SPEED

    def update(self):
        """更新挡板位置，处理边界碰撞。"""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed_x
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed_x

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

    def reset(self):
        """重置挡板到初始位置。"""
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20


class Ball(pygame.sprite.Sprite):
    """
    小球精灵类，处理移动和碰撞反弹。

    属性:
        image: 小球表面
        rect: 小球矩形
        speed_x: 水平速度
        speed_y: 垂直速度
    """

    def __init__(self):
        """初始化小球，创建圆形表面并设置初始状态。"""
        super().__init__()
        self.image = pygame.Surface((BALL_SIZE, BALL_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(
            self.image, BALL_COLOR,
            (BALL_SIZE // 2, BALL_SIZE // 2),
            BALL_SIZE // 2
        )
        self.rect = self.image.get_rect()
        self.speed_x = 0
        self.speed_y = 0
        self.reset()

    def update(self):
        """更新小球位置，处理墙壁碰撞反弹。"""
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:
            self.speed_x = -self.speed_x
            if self.rect.left <= 0:
                self.rect.left = 0
            if self.rect.right >= SCREEN_WIDTH:
                self.rect.right = SCREEN_WIDTH

        if self.rect.top <= 0:
            self.speed_y = -self.speed_y
            self.rect.top = 0

    def reset(self):
        """重置小球到挡板上方，设置初始速度。"""
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 45
        self.speed_x = BALL_SPEED_X * random.choice([-1, 1])
        self.speed_y = BALL_SPEED_Y

    def bounce_off_paddle(self, paddle):
        """
        小球与挡板碰撞后的反弹逻辑。

        参数:
            paddle: 挡板精灵对象
        """
        self.speed_y = -abs(self.speed_y)

        hit_pos = (self.rect.centerx - paddle.rect.left) / paddle.rect.width
        angle_factor = (hit_pos - 0.5) * 2
        base_speed = 4
        self.speed_x = base_speed * angle_factor

        self.rect.bottom = paddle.rect.top

    def bounce_off_brick(self, brick):
        """
        小球与砖块碰撞后的反弹逻辑。

        参数:
            brick: 砖块精灵对象
        """
        overlap_left = self.rect.right - brick.rect.left
        overlap_right = brick.rect.right - self.rect.left
        overlap_top = self.rect.bottom - brick.rect.top
        overlap_bottom = brick.rect.bottom - self.rect.top

        min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

        if min_overlap == overlap_top or min_overlap == overlap_bottom:
            self.speed_y = -self.speed_y
        else:
            self.speed_x = -self.speed_x


class Brick(pygame.sprite.Sprite):
    """
    砖块精灵类。

    属性:
        image: 砖块表面
        rect: 砖块矩形
        points: 击碎砖块得分
    """

    def __init__(self, x, y, color, points):
        """
        初始化砖块。

        参数:
            x: 砖块左上角x坐标
            y: 砖块左上角y坐标
            color: 砖块颜色RGB元组
            points: 击碎得分
        """
        super().__init__()
        self.image = pygame.Surface((BRICK_WIDTH, BRICK_HEIGHT))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.points = points
