import random
from constants import *
from circleshape import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        rotate_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        ast_vector_one = self.velocity.rotate(rotate_angle)
        ast_vector_two = self.velocity.rotate(-rotate_angle)

        ast_one = Asteroid(self.position.x, self.position.y, new_radius)
        ast_one.velocity = 1.2 * ast_vector_one
        ast_two = Asteroid(self.position.x, self.position.y, new_radius)
        ast_two.velocity = 1.2 * ast_vector_two
