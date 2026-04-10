import pygame
from sprites import Paddle, Ball, Brick
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    BRICK_ROWS, BRICK_COLS, BRICK_WIDTH, BRICK_HEIGHT,
    BRICK_SPACING, BRICK_OFFSET_TOP, BRICK_OFFSET_LEFT,
    BRICK_COLORS, BRICK_SCORES, INITIAL_LIVES
)


class GameState:
    """
    游戏状态枚举。
    """
    PLAYING = 0
    GAME_OVER = 1
    WIN = 2


class Game:
    """
    游戏核心逻辑管理器。

    属性:
        paddle: 挡板精灵
        ball: 小球精灵
        bricks: 砖块精灵组
        all_sprites: 所有精灵组
        score: 当前分数
        lives: 剩余生命
        state: 游戏状态
    """

    def __init__(self):
        """初始化游戏，创建所有游戏对象。"""
        self.paddle = Paddle()
        self.ball = Ball()
        self.bricks = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()

        self.score = 0
        self.lives = INITIAL_LIVES
        self.state = GameState.PLAYING

        self._create_bricks()
        self._setup_sprite_groups()

    def _create_bricks(self):
        """创建砖块矩阵，5行8列，不同行使用不同颜色。"""
        for row in range(BRICK_ROWS):
            for col in range(BRICK_COLS):
                x = BRICK_OFFSET_LEFT + col * (BRICK_WIDTH + BRICK_SPACING)
                y = BRICK_OFFSET_TOP + row * (BRICK_HEIGHT + BRICK_SPACING)
                color = BRICK_COLORS[row]
                points = BRICK_SCORES[row]
                brick = Brick(x, y, color, points)
                self.bricks.add(brick)

    def _setup_sprite_groups(self):
        """设置精灵组，将所有精灵加入all_sprites。"""
        self.all_sprites.add(self.paddle)
        self.all_sprites.add(self.ball)
        self.all_sprites.add(self.bricks)

    def handle_input(self, event):
        """
        处理键盘输入事件。

        参数:
            event: pygame事件对象
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.reset()

    def update(self):
        """更新游戏逻辑，处理所有碰撞检测。"""
        if self.state != GameState.PLAYING:
            return

        self.all_sprites.update()
        self._handle_collisions()
        self._check_ball_fall()
        self._check_win_condition()

    def _handle_collisions(self):
        """处理所有碰撞检测。"""
        self._handle_paddle_collision()
        self._handle_brick_collisions()

    def _handle_paddle_collision(self):
        """处理小球与挡板的碰撞。"""
        if pygame.sprite.collide_rect(self.ball, self.paddle):
            self.ball.bounce_off_paddle(self.paddle)

    def _handle_brick_collisions(self):
        """处理小球与砖块的碰撞，使用pygame.sprite碰撞检测。"""
        bricks_hit = pygame.sprite.spritecollide(self.ball, self.bricks, True)
        for brick in bricks_hit:
            self.score += brick.points
            self.ball.bounce_off_brick(brick)

    def _check_ball_fall(self):
        """检测小球是否掉落底部，扣减生命。"""
        if self.ball.rect.top >= SCREEN_HEIGHT:
            self.lives -= 1
            if self.lives <= 0:
                self.state = GameState.GAME_OVER
            else:
                self.ball.reset()
                self.paddle.reset()

    def _check_win_condition(self):
        """检测是否击碎所有砖块，获胜。"""
        if len(self.bricks) == 0:
            self.state = GameState.WIN

    def reset(self):
        """重置游戏到初始状态。"""
        self.paddle.reset()
        self.ball.reset()

        self.bricks.empty()
        self.all_sprites.empty()

        self.score = 0
        self.lives = INITIAL_LIVES
        self.state = GameState.PLAYING

        self._create_bricks()
        self._setup_sprite_groups()
