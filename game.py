import asyncio
import math
import random
import pygame

from player import Player
from enemy import Enemy
from world import World
from items import ItemManager
from particles import ParticleSystem
from hud import HUD


def load_image(path, alpha=False):
    image = pygame.image.load(path)
    return image.convert_alpha() if alpha else image.convert()


def draw_bar(screen, x, y, width, height, value, maximum, fill, back):
    pygame.draw.rect(screen, back, (x, y, width, height), border_radius=4)
    amount = int(width * max(0, value) / maximum)
    if amount:
        pygame.draw.rect(screen, fill, (x, y, amount, height), border_radius=4)


async def run_game(screen, clock):
    try:
        grass = load_image("assets/grass.png")
        character_image = load_image("assets/character.png", True)
        tree = load_image("assets/tree.png", True)
        rock = load_image("assets/rock.png", True)
    except (pygame.error, FileNotFoundError) as error:
        print("Could not load an asset:", error)
        return True

    world = World(grass, tree, rock)
    player = Player(0, 0, character_image)
    items = ItemManager()
    particles = ParticleSystem()
    hud = HUD(world.size)

    rng = random.Random()
    enemies = []
    for _ in range(7):
        angle = rng.random() * math.tau
        distance = rng.randint(230, 390)
        enemies.append(Enemy(math.cos(angle) * distance, math.sin(angle) * distance))

    font = pygame.font.Font(None, 25)
    small_font = pygame.font.Font(None, 20)
    title_font = pygame.font.Font(None, 62)

    score = 0
    running = True

    while running:
        now = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return True
                if event.key == pygame.K_SPACE and player.health > 0:
                    if player.attack(now, enemies):
                        particles.emit_slash(player.x, player.y, player.facing)

        if player.health > 0:
            keys = pygame.key.get_pressed()
            player.update(keys, world, now)

            for enemy in enemies:
                damage = enemy.update(player.x, player.y, world, now)
                if damage and player.take_damage(damage, now):
                    particles.emit_damage(player.x, player.y, damage)

            alive_enemies = []
            defeated = 0
            for enemy in enemies:
                if enemy.health > 0:
                    alive_enemies.append(enemy)
                else:
                    defeated += 1
                    items.spawn_drop(enemy.x, enemy.y)
                    particles.emit_burst(enemy.x, enemy.y, (71, 184, 118))

            if defeated:
                score += defeated
                enemies = alive_enemies
                for _ in range(defeated):
                    angle = rng.random() * math.tau
                    distance = rng.randint(260, 420)
                    enemies.append(
                        Enemy(
                            player.x + math.cos(angle) * distance,
                            player.y + math.sin(angle) * distance,
                        )
                    )

            items.update(player, now)
            particles.update(now)

        camera_x = player.x - screen.get_width() // 2
        camera_y = player.y - screen.get_height() // 2

        world.draw_ground(screen, camera_x, camera_y)
        world.draw_objects(screen, camera_x, camera_y)
        items.draw(screen, camera_x, camera_y, now)
        for enemy in enemies:
            enemy.draw(screen, camera_x, camera_y, now)
        player.draw(screen, camera_x, camera_y, now)
        particles.draw(screen, camera_x, camera_y, now)

        hud.draw(screen, player, enemies, world, score, items.coins_collected, now)

        if player.health <= 0:
            overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            overlay.fill((10, 10, 10, 145))
            screen.blit(overlay, (0, 0))
            over_text = title_font.render("GAME OVER", True, (238, 110, 102))
            hint_text = font.render("Press ESC to return to menu", True, (235, 235, 220))
            screen.blit(over_text, over_text.get_rect(center=(320, 290)))
            screen.blit(hint_text, hint_text.get_rect(center=(320, 345)))

        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

    return True
