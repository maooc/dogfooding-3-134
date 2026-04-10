"""
Breakout Game - Sprites Module

包含所有游戏精灵类定义：Ball（小球）、Paddle（挡板）、Brick（砖块）。
"""

import pygame
import math
import random
import settings


class Paddle(pygame.sprite.Sprite):
    """
    挡板类，玩家控制的底部挡板。

    Attributes:
        image: 挡板的表面图像
        rect: 挡板的矩形区域
        speed: 挡板移动速度
    """

    def __init__(self):
        """初始化挡板，设置位置和尺寸。"""
        super().__init__()
        self.image = pygame.Surface([settings.PADDLE_WIDTH, settings.PADDLE_HEIGHT])
        self.image.fill(settings.COLOR_WHITE)
        self.rect = self.image.get_rect()
        self.speed = settings.PADDLE_SPEED
        self.reset_position()

    def reset_position(self):
        """将挡板重置到初始位置（底部居中）。"""
        self.rect.x = (settings.SCREEN_WIDTH - settings.PADDLE_WIDTH) // 2
        self.rect.y = settings.SCREEN_HEIGHT - settings.PADDLE_Y_OFFSET

    def update(self):
        """更新挡板位置，确保不超出屏幕边界。"""
        # 确保挡板不超出左边界
        if self.rect.left < 0:
            self.rect.left = 0
        # 确保挡板不超出右边界
        if self.rect.right > settings.SCREEN_WIDTH:
            self.rect.right = settings.SCREEN_WIDTH

    def move_left(self):
        """向左移动挡板。"""
        self.rect.x -= self.speed
        self.update()

    def move_right(self):
        """向右移动挡板。"""
        self.rect.x += self.speed
        self.update()


class Ball(pygame.sprite.Sprite):
    """
    小球类，游戏中的主要交互对象。

    Attributes:
        image: 小球的表面图像
        rect: 小球的矩形区域
        velocity_x: 水平方向速度
        velocity_y: 垂直方向速度
        speed: 当前速度大小
        active: 小球是否处于活动状态
    """

    def __init__(self):
        """初始化小球，设置初始位置和速度。"""
        super().__init__()
        self.image = pygame.Surface([settings.BALL_SIZE, settings.BALL_SIZE])
        self.image.fill(settings.COLOR_WHITE)
        # 设置透明背景，使小球呈圆形
        self.image.set_colorkey(settings.COLOR_BLACK)
        pygame.draw.circle(
            self.image,
            settings.COLOR_WHITE,
            (settings.BALL_SIZE // 2, settings.BALL_SIZE // 2),
            settings.BALL_SIZE // 2
        )
        self.rect = self.image.get_rect()
        self.speed = settings.BALL_SPEED
        self.velocity_x = 0
        self.velocity_y = 0
        self.active = False
        self.reset()

    def reset(self):
        """
        重置小球到初始状态。
        小球位于挡板上方，等待发射。
        """
        self.active = False
        self.speed = settings.BALL_SPEED
        self.rect.centerx = settings.SCREEN_WIDTH // 2
        self.rect.centery = settings.SCREEN_HEIGHT - settings.PADDLE_Y_OFFSET - settings.BALL_SIZE

    def launch(self):
        """
        发射小球，赋予随机初始角度（向上）。
        角度范围：30度到150度（确保向上发射）
        """
        if not self.active:
            self.active = True
            angle = random.uniform(30, 150)
            rad = math.radians(angle)
            self.velocity_x = self.speed * math.cos(rad)
            self.velocity_y = -self.speed * math.sin(rad)

    def update(self):
        """
        更新小球位置，处理墙壁碰撞。
        """
        if not self.active:
            return

        # 更新位置
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y

        # 左墙碰撞
        if self.rect.left <= 0:
            self.rect.left = 0
            self.velocity_x = abs(self.velocity_x)

        # 右墙碰撞
        if self.rect.right >= settings.SCREEN_WIDTH:
            self.rect.right = settings.SCREEN_WIDTH
            self.velocity_x = -abs(self.velocity_x)

        # 顶墙碰撞
        if self.rect.top <= 0:
            self.rect.top = 0
            self.velocity_y = abs(self.velocity_y)

    def bounce_off_paddle(self, paddle):
        """
        处理与挡板的碰撞反弹。
        根据击中挡板的位置调整反弹角度，符合物理直觉。

        Args:
            paddle: 挡板对象
        """
        # 计算小球击中挡板的相对位置（-1到1，0为挡板中心）
        hit_pos = (self.rect.centerx - paddle.rect.centerx) / (paddle.rect.width / 2)

        # 限制范围
        hit_pos = max(-1, min(1, hit_pos))

        # 根据击中位置计算反弹角度（45度到135度）
        angle = 90 - hit_pos * 45
        rad = math.radians(angle)

        # 更新速度
        self.velocity_x = self.speed * math.cos(rad)
        self.velocity_y = -self.speed * math.sin(rad)

        # 确保小球在挡板上方
        self.rect.bottom = paddle.rect.top

    def bounce_off_brick(self, brick):
        """
        处理与砖块的碰撞反弹。
        根据碰撞方向决定反弹方式。

        Args:
            brick: 砖块对象
        """
        # 确定碰撞方向
        overlap_left = self.rect.right - brick.rect.left
        overlap_right = brick.rect.right - self.rect.left
        overlap_top = self.rect.bottom - brick.rect.top
        overlap_bottom = brick.rect.bottom - self.rect.top

        min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

        if min_overlap == overlap_left or min_overlap == overlap_right:
            # 水平碰撞，反转x方向
            self.velocity_x = -self.velocity_x
        else:
            # 垂直碰撞，反转y方向
            self.velocity_y = -self.velocity_y

    def increase_speed(self):
        """增加小球速度。"""
        self.speed += settings.BALL_SPEED_INCREMENT
        # 保持当前方向，只改变速度大小
        current_speed = math.sqrt(self.velocity_x ** 2 + self.velocity_y ** 2)
        if current_speed > 0:
            self.velocity_x = (self.velocity_x / current_speed) * self.speed
            self.velocity_y = (self.velocity_y / current_speed) * self.speed

    def is_out(self):
        """
        检查小球是否掉落到底部。

        Returns:
            bool: 如果小球掉出屏幕底部返回True
        """
        return self.rect.top > settings.SCREEN_HEIGHT


class Brick(pygame.sprite.Sprite):
    """
    砖块类，游戏中的可破坏目标。

    Attributes:
        image: 砖块的表面图像
        rect: 砖块的矩形区域
        color: 砖块颜色
        points: 砖块分值
    """

    def __init__(self, x, y, color, row):
        """
        初始化砖块。

        Args:
            x: 砖块左上角的x坐标
            y: 砖块左上角的y坐标
            color: 砖块颜色
            row: 砖块所在行（用于计算分值）
        """
        super().__init__()
        self.image = pygame.Surface([settings.BRICK_WIDTH, settings.BRICK_HEIGHT])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.color = color
        # 越上面的砖块分值越高
        self.points = (settings.BRICK_ROWS - row) * 10

    def get_points(self):
        """
        获取砖块的分值。

        Returns:
            int: 砖块分值
        """
        return self.points
