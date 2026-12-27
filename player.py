import math
import pygame


class Player:
    def __init__(self, x, y, image):
        self.x = float(x)
            self.y = float(y)
            self.image = pygame.transform.scale(image, (48, 48))
            self.speed = 3.2
            self.max_health = 100
            self.health = self.max_health
            self.facing = pygame.Vector2(0, 1)
            self.attack_cooldown = 380
            self.last_attack = -self.attack_cooldown
            self.attack_until = 0
            self.invulnerable_until = 0
            self.rect = pygame.Rect(0, 0, 24, 22)

    def update(self, keys, world, now):
        move = pygame.Vector2(0, 0)
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                    move.x -= 1
                    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                        move.x += 1
                        if keys[pygame.K_w] or keys[pygame.K_UP]:
                            move.y -= 1
                            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                                move.y += 1

        if move.length_squared():
            move = move.normalize()
            self.facing = move
            self._move_axis(move.x * self.speed, 0, world)
            self._move_axis(0, move.y * self.speed, world)

    def _move_axis(self, dx, dy, world):
        self.x += dx
        self.y += dy
        self.rect.center = (round(self.x), round(self.y + 9))
        if world.collides(self.rect):
            self.x -= dx
            self.y -= dy
            self.rect.center = (round(self.x), round(self.y + 9))

    def attack(self, now, enemies):
        if now - self.last_attack < self.attack_cooldown:
            return False

        self.last_attack = now
        self.attack_until = now + 150

        # A short directional melee strike; only enemies in front are hit.
                hit_any = False
        for enemy in enemies:
                    offset = pygame.Vector2(enemy.x - self.x, enemy.y - self.y)
                                distance = offset.length()
                                if distance <= 62 and distance > 0:
                                            direction = offset.normalize()
                                                            if self.facing.dot(direction) > 0.15:
                                                                        enemy.take_damage(35, now)
                                                                                            hit_any = True
                                                                                return hit_any

    def take_damage(self, amount, now):
                if now >= self.invulnerable_until:
                                    self.health = max(0, self.health - amount)
                                                self.invulnerable_until = now + 700
                                                return True
                        return False

    def draw(self, screen, camera_x, camera_y, now):
                # Blink briefly after taking damage.
                        if now < self.invulnerable_until and (now // 90) % 2 == 0:
                                            return
                                draw_x = int(self.x - camera_x)
                                draw_y = int(self.y - camera_y)
                                screen.blit(self.image, self.image.get_rect(midbottom=(draw_x, draw_y + 25)))

        if now < self.attack_until:
                    center = (draw_x + int(self.facing.x * 27), draw_y + 10 + int(self.facing.y * 27))
                                pygame.draw.circle(screen, (242, 224, 153), center, 25, 3)
                    