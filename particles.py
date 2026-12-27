import math
import random
import pygame


class Particle:
    def __init__(self, x, y, vx, vy, color, radius, lifetime, gravity=0.0):
        self.x = float(x)
        self.y = float(y)
        self.vx = float(vx)
        self.vy = float(vy)
        self.color = color
        self.radius = float(radius)
        self.start_radius = float(radius)
        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = lifetime
        self.gravity = gravity

    def is_alive(self, now):
        return now - self.spawn_time < self.lifetime

    def update(self, now):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravity
        self.vx *= 0.96
        self.vy *= 0.96

        progress = (now - self.spawn_time) / max(1, self.lifetime)
        self.radius = max(0.5, self.start_radius * (1.0 - progress))

    def draw(self, screen, camera_x, camera_y):
        sx = int(self.x - camera_x)
        sy = int(self.y - camera_y)
        if -20 < sx < screen.get_width() + 20 and -20 < sy < screen.get_height() + 20:
            pygame.draw.circle(screen, self.color, (sx, sy), int(self.radius))


class FloatingText:
    def __init__(self, x, y, text, color, lifetime=750):
        self.x = float(x)
        self.y = float(y)
        self.text = str(text)
        self.color = color
        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = lifetime
        self.vy = -0.65

    def is_alive(self, now):
        return now - self.spawn_time < self.lifetime

    def update(self, now):
        self.y += self.vy
        self.vy *= 0.98

    def draw(self, screen, font, camera_x, camera_y, now):
        sx = int(self.x - camera_x)
        sy = int(self.y - camera_y)
        progress = (now - self.spawn_time) / max(1, self.lifetime)
        alpha = max(0, min(255, int(255 * (1.0 - progress))))

        surface = font.render(self.text, True, self.color)
        surface.set_alpha(alpha)
        screen.blit(surface, surface.get_rect(center=(sx, sy)))


class ParticleSystem:
    def __init__(self):
        self.particles = []
        self.texts = []
        self.rng = random.Random()
        self.font = pygame.font.Font(None, 22)

    def emit_burst(self, x, y, color, count=14, speed=2.8, lifetime=420):
        for _ in range(count):
            angle = self.rng.random() * math.tau
            mag = self.rng.uniform(0.5, speed)
            vx = math.cos(angle) * mag
            vy = math.sin(angle) * mag
            radius = self.rng.uniform(2.5, 5.0)
            self.particles.append(Particle(x, y, vx, vy, color, radius, lifetime))

    def emit_slash(self, x, y, facing):
        base_angle = math.atan2(facing.y, facing.x)
        for _ in range(10):
            angle = base_angle + self.rng.uniform(-0.7, 0.7)
            mag = self.rng.uniform(1.8, 3.8)
            vx = math.cos(angle) * mag
            vy = math.sin(angle) * mag
            self.particles.append(
                Particle(x, y, vx, vy, (245, 228, 155), 3.5, 260)
            )

    def emit_heal(self, x, y, amount):
        for _ in range(8):
            vx = self.rng.uniform(-0.8, 0.8)
            vy = self.rng.uniform(-2.0, -0.8)
            self.particles.append(
                Particle(x, y, vx, vy, (125, 240, 160), 3.5, 480)
            )
        self.add_text(x, y - 18, f"+{amount}", (140, 245, 165))

    def emit_damage(self, x, y, amount):
        self.emit_burst(x, y, (235, 95, 90), count=10, speed=2.4, lifetime=340)
        self.add_text(x, y - 18, f"-{amount}", (245, 115, 105))

    def add_text(self, x, y, text, color):
        self.texts.append(FloatingText(x, y, text, color))

    def update(self, now):
        alive_particles = []
        for particle in self.particles:
            if particle.is_alive(now):
                particle.update(now)
                alive_particles.append(particle)
        self.particles = alive_particles

        alive_texts = []
        for text in self.texts:
            if text.is_alive(now):
                text.update(now)
                alive_texts.append(text)
        self.texts = alive_texts

    def draw(self, screen, camera_x, camera_y, now):
        for particle in self.particles:
            particle.draw(screen, camera_x, camera_y)
        for text in self.texts:
            text.draw(screen, self.font, camera_x, camera_y, now)