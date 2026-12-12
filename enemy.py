import pygame
import random
import math


class Enemy:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.size = 32
        self.health = 100
        self.max_health = 100

        self.speed = 1.2
        self.attack_damage = 5

        self.last_attack = 0
        self.last_hit = 0
        self.last_direction_change = 0

        self.direction_x = 0
        self.direction_y = 0

    def update(self, player_x, player_y):

        current_time = pygame.time.get_ticks()

        dx = player_x - self.x
        dy = player_y - self.y

        distance = math.hypot(dx, dy)

        if distance < 250 and distance > 0:

            self.direction_x = dx / distance
            self.direction_y = dy / distance

        elif current_time - self.last_direction_change > 1500:

            self.direction_x = random.uniform(-1, 1)
            self.direction_y = random.uniform(-1, 1)

            self.last_direction_change = current_time

        self.x += self.direction_x * self.speed
        self.y += self.direction_y * self.speed

        if distance < 38:

            if current_time - self.last_attack > 1000:

                self.last_attack = current_time
                return self.attack_damage

        return 0

    def take_damage(self, damage):

        current_time = pygame.time.get_ticks()

        if current_time - self.last_hit > 250:

            self.health -= damage
            self.last_hit = current_time

    def draw(self, screen, camera_x, camera_y):

        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)

        # Slime body
        pygame.draw.ellipse(screen,
                            (65, 190, 105),
                            (screen_x, screen_y, self.size, self.size)
            )

        pygame.draw.ellipse(screen,
                            (115, 225, 145),
                            (screen_x + 6, screen_y + 5, 10, 7)
            )

        # Eyes
        pygame.draw.circle(screen,
                           (20, 35, 25),
                           (screen_x + 10, screen_y + 14),
                           2
            )

        pygame.draw.circle(screen,
                           (20, 35, 25),
                           (screen_x + 22, screen_y + 14),
                           2
            )

        # Health bar
        pygame.draw.rect(screen,
                         (70, 25, 25),
                         (screen_x, screen_y - 9, self.size, 5)
            )

        health_width = int(self.size * (self.health / self.max_health))

        pygame.draw.rect(screen,
                         (220, 65, 65),
                         (screen_x, screen_y - 9, health_width, 5)
            )