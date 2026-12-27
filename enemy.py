import math
import random
import pygame


class Enemy:
        def __init__(self, x, y):
                        self.x = float(x)
                                self.y = float(y)
                                self.size = 30
                                self.health = 70
                                self.max_health = 70
                                self.speed = random.uniform(1.05, 1.45)
                                self.damage = 8
                                self.last_attack = 0
                                self.last_hit = 0
                                self.wander_angle = random.random() * math.tau
                                self.wander_change = 0
                                self.rect = pygame.Rect(0, 0, 23, 20)

    def update(self, player_x, player_y, world, now):
                dx = player_x - self.x
                        dy = player_y - self.y
                        distance = math.hypot(dx, dy)

        if distance < 300 and distance > 0:
                    direction = pygame.Vector2(dx, dy).normalize()
                                speed = self.speed if distance > 34 else 0
                                self._move(direction.x * speed, direction.y * speed, world)
        else:
                    if now >= self.wander_change:
                                            self.wander_angle = random.random() * math.tau
                                                            self.wander_change = now + random.randint(900, 2200)
                                                        self._move(math.cos(self.wander_angle) * self.speed * 0.35,
                                                                                          math.sin(self.wander_angle) * self.speed * 0.35, world)

        dx = player_x - self.x
        dy = player_y - self.y
        distance = math.hypot(dx, dy)
        if distance < 39 and now - self.last_attack >= 950:
                    self.last_attack = now
                                return self.damage
        return 0

    def _move(self, dx, dy, world):
                self.x += dx
                        self.rect.center = (round(self.x), round(self.y + 5))
                        if world.collides(self.rect):
                                    self.x -= dx
                                                self.wander_angle += random.uniform(0.8, 2.2)
                                            self.y += dy
                                            self.rect.center = (round(self.x), round(self.y + 5))
                                            if world.collides(self.rect):
                                                        self.y -= dy
                                                                    self.wander_angle += random.uniform(0.8, 2.2)

    def take_damage(self, damage, now):
                if now - self.last_hit >= 120:
                                    self.health -= damage
                                                self.last_hit = now
                                                # Small knockback away from the player is handled by the next chase update.
                                                
    def draw(self, screen, camera_x, camera_y, now):
                sx = int(self.x - camera_x)
                        sy = int(self.y - camera_y)

        # Original slime creature drawn in code to avoid requiring another asset.
                bob = int(math.sin(now / 130 + self.x) * 2)
                        body = pygame.Rect(sx - 15, sy - 13 + bob, 30, 26)
                        pygame.draw.ellipse(screen, (35, 93, 75), body.move(0, 3))
                        pygame.draw.ellipse(screen, (71, 184, 118), body)
                        pygame.draw.ellipse(screen, (124, 220, 151), (sx - 8, sy - 9 + bob, 10, 6))
                        pygame.draw.circle(screen, (22, 37, 31), (sx - 6, sy + bob), 2)
                        pygame.draw.circle(screen, (22, 37, 31), (sx + 6, sy + bob), 2)

        if self.health < self.max_health:
                    bar = pygame.Rect(sx - 16, sy - 23, 32, 4)
                                pygame.draw.rect(screen, (55, 28, 29), bar)
                                fill = int(32 * max(0, self.health) / self.max_health)
                                pygame.draw.rect(screen, (221, 75, 75), (bar.x, bar.y, fill, 4))
                    