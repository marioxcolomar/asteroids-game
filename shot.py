import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH, SHORT_RADIUS


class Shot(CircleShape):
    def __init__(
        self,
        x,
        y,
    ):
        super().__init__(x, y, SHORT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (255, 255, 255),
            (self.position.x, self.position.y),
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt
