import math
import random
import pygame


class Item:
    def __init__(self, x, y, kind, lifetime=15000):
        self.x = float(x)
        self.y = float(y)
        self.kind = kind
        self.radius = 10
        self.collected = False
        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = lifetime
        self.magnet_range = 85
        self.pickup_range = 24
        self.pull_speed = 3.6

    def is_expired(self, now):
        return now - self.spawn_time >= self.lifetime

    def update(self, player, now):
        if self.collected or self.is_expired(now):
            return False

        dx = player.x - self.x
        dy = player.y - self.y
        distance = math.hypot(dx, dy)

        if 0 < distance < self.magnet_range:
            self.x += (dx / distance) * self.pull_speed
            self.y += (dy / distance) * self.pull_speed

        if distance <= self.pickup_range:
            if self.apply(player, now):
                self.collected = True
                return True
        return False

    def apply(self, player, now):
        return False

    def draw(self, screen, camera_x, camera_y, now):
        age = now - self.spawn_time
        if age > self.lifetime - 3000 and (now // 120) % 2 == 0:
            return

        bob = math.sin(now / 170 + self.x * 0.1) * 3
        sx = int(self.x - camera_x)
        sy = int(self.y - camera_y + bob)

        if -40 < sx < screen.get_width() + 40 and -40 < sy < screen.get_height() + 40:
            self._draw_shape(screen, sx, sy, now)

    def _draw_shape(self, screen, sx, sy, now):
        pygame.draw.circle(screen, (220, 220, 220), (sx, sy), self.radius)


class HealthOrb(Item):
    def __init__(self, x, y, heal=20):
        super().__init__(x, y, "health")
        self.heal = heal

    def apply(self, player, now):
        if player.health >= player.max_health:
            return False
        player.health = min(player.max_health, player.health + self.heal)
        return True

    def _draw_shape(self, screen, sx, sy, now):
        pulse = int(math.sin(now / 200) * 2)
        pygame.draw.circle(screen, (42, 130, 82), (sx, sy), self.radius + 3 + pulse, 2)
        pygame.draw.circle(screen, (72, 199, 120), (sx, sy), self.radius)
        pygame.draw.circle(screen, (175, 250, 198), (sx - 3, sy - 3), 4)


class SpeedBoost(Item):
    def __init__(self, x, y, bonus=1.4, duration=5000):
        super().__init__(x, y, "speed")
        self.bonus = bonus
        self.duration = duration

    def apply(self, player, now):
        player.speed = 3.2 + self.bonus
        player.speed_boost_until = now + self.duration
        return True

    def _draw_shape(self, screen, sx, sy, now):
        points = [
            (sx, sy - 11),
            (sx + 9, sy),
            (sx, sy + 11),
            (sx - 9, sy),
        ]
        pygame.draw.polygon(screen, (75, 175, 240), points)
        pygame.draw.polygon(screen, (195, 238, 255), points, 2)


class ShieldOrb(Item):
    def __init__(self, x, y, duration=4000):
        super().__init__(x, y, "shield")
        self.duration = duration

    def apply(self, player, now):
        player.invulnerable_until = max(player.invulnerable_until, now + self.duration)
        return True

    def _draw_shape(self, screen, sx, sy, now):
        pygame.draw.circle(screen, (125, 110, 235), (sx, sy), self.radius + 1)
        pygame.draw.circle(screen, (205, 195, 255), (sx, sy), self.radius - 3, 2)


class WildCoin(Item):
    def __init__(self, x, y, value=1):
        super().__init__(x, y, "coin")
        self.value = value

    def apply(self, player, now):
        return True

    def _draw_shape(self, screen, sx, sy, now):
        width = max(4, int(abs(math.cos(now / 190 + self.x)) * 16))
        rect = pygame.Rect(sx - width // 2, sy - 9, width, 18)
        pygame.draw.ellipse(screen, (235, 195, 70), rect)
        pygame.draw.ellipse(screen, (255, 240, 160), rect, 2)


class ItemManager:
    def __init__(self):
        self.items = []
        self.coins_collected = 0
        self.rng = random.Random()

    def spawn_drop(self, x, y):
        roll = self.rng.random()
        if roll < 0.35:
            self.items.append(HealthOrb(x, y))
        elif roll < 0.55:
            self.items.append(WildCoin(x, y))
        elif roll < 0.70:
            self.items.append(SpeedBoost(x, y))
        elif roll < 0.80:
            self.items.append(ShieldOrb(x, y))

    def update(self, player, now):
        if hasattr(player, "speed_boost_until") and now >= player.speed_boost_until:
            player.speed = 3.2

        remaining = []
        for item in self.items:
            if item.update(player, now):
                if item.kind == "coin":
                    self.coins_collected += item.value
            elif not item.collected and not item.is_expired(now):
                remaining.append(item)
        self.items = remaining

    def draw(self, screen, camera_x, camera_y, now):
        for item in self.items:
            item.draw(screen, camera_x, camera_y, now)
