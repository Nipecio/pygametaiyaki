import pygame


class Minimap:
    def __init__(self, world_size, width=120, height=120):
        self.world_size = world_size
        self.width = width
        self.height = height
        self.margin = 14

    def _to_map(self, wx, wy, screen_w):
        half = self.world_size / 2
        nx = (wx + half) / self.world_size
        ny = (wy + half) / self.world_size
        map_x = screen_w - self.width - self.margin
        map_y = self.margin
        px = map_x + int(max(0.0, min(1.0, nx)) * self.width)
        py = map_y + int(max(0.0, min(1.0, ny)) * self.height)
        return px, py

    def draw(self, screen, player, enemies, world):
        screen_w = screen.get_width()
        map_x = screen_w - self.width - self.margin
        map_y = self.margin

        bg = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        bg.fill((14, 24, 21, 185))
        screen.blit(bg, (map_x, map_y))
        pygame.draw.rect(
            screen,
            (105, 139, 111),
            (map_x, map_y, self.width, self.height),
            2,
            border_radius=4,
        )

        for _, ox, oy, kind in world.objects:
            px, py = self._to_map(ox, oy, screen_w)
            color = (46, 102, 68) if kind == "tree" else (110, 116, 114)
            pygame.draw.circle(screen, color, (px, py), 1)

        for enemy in enemies:
            ex, ey = self._to_map(enemy.x, enemy.y, screen_w)
            pygame.draw.circle(screen, (225, 85, 85), (ex, ey), 2)

        px, py = self._to_map(player.x, player.y, screen_w)
        pygame.draw.circle(screen, (245, 240, 165), (px, py), 3)


class WaveBanner:
    def __init__(self):
        self.text = ""
        self.show_until = 0
        self.font = pygame.font.Font(None, 42)

    def trigger(self, text, now, duration=2200):
        self.text = text
        self.show_until = now + duration

    def draw(self, screen, now):
        if now >= self.show_until or not self.text:
            return

        remaining = self.show_until - now
        alpha = min(255, int(remaining / 400 * 255)) if remaining < 400 else 255

        surface = self.font.render(self.text, True, (242, 238, 195))
        surface.set_alpha(alpha)
        rect = surface.get_rect(center=(screen.get_width() // 2, 92))
        screen.blit(surface, rect)


class HUD:
    def __init__(self, world_size):
        self.minimap = Minimap(world_size)
        self.banner = WaveBanner()
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 20)

    def draw(self, screen, player, enemies, world, score, coins, now):
        pygame.draw.rect(screen, (45, 28, 30), (16, 16, 180, 16), border_radius=4)
        hp_w = int(180 * max(0, player.health) / player.max_health)
        if hp_w:
            pygame.draw.rect(screen, (95, 201, 118), (16, 16, hp_w, 16), border_radius=4)

        hp_text = self.small_font.render(
            f"HP {player.health}/{player.max_health}", True, (240, 240, 225)
        )
        screen.blit(hp_text, (22, 17))

        score_text = self.font.render(f"Slimes defeated: {score}", True, (240, 240, 225))
        screen.blit(score_text, (16, 40))

        coin_text = self.font.render(f"Coins: {coins}", True, (245, 215, 105))
        screen.blit(coin_text, (16, 64))

        self.minimap.draw(screen, player, enemies, world)
        self.banner.draw(screen, now)
