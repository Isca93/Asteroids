from constants import *
from circleshape import *
from logger import *
import random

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
        else:
            log_event("asteroid_split")
            boh = random.uniform(20, 50)
            a1 = self.velocity.rotate(boh) * 1.2
            a2 = self.velocity.rotate(-boh) * 1.2
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            primo = Asteroid(self.position.x, self.position.y, new_radius)
            secondo = Asteroid(self.position.x, self.position.y, new_radius)
            primo.velocity = a1
            secondo.velocity = a2
