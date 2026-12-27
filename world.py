import math
import random
import pygame


class World:
        def __init__(self, grass_image, tree_image, rock_image, size=2200):
                        self.size = size
                                self.grass = pygame.transform.scale(grass_image, (32, 32))
                                self.tree = pygame.transform.scale(tree_image, (64, 88))
                                self.rock = pygame.transform.scale(rock_image, (34, 34))
                                self.objects = []
                                self.obstacles = []

        rng = random.Random(18)
                half = size // 2
                for _ in range(145):
                            x = rng.randint(-half, half)
                                        y = rng.randint(-half, half)
                                        if math.hypot(x, y) < 145:
                                                    continue
                                        if rng.random() < 0.68:
                                                    image = self.tree
                                                                    obstacle = pygame.Rect(x - 17, y + 12, 34, 23)
                                                                    kind = "tree"
                                        else:
                                                    image = self.rock
                                                                    obstacle = pygame.Rect(x - 13, y - 10, 26, 22)
                                                                    kind = "rock"
                                                                self.objects.append((image, x, y, kind))
                                                                self.obstacles.append(obstacle)

    def collides(self, rect):
                # World boundaries keep the player and mobs inside the map.
                        half = self.size // 2
                                if rect.left < -half or rect.right > half or rect.top < -half or rect.bottom > half:
                                            return True
                                return any(rect.colliderect(obstacle) for obstacle in self.obstacles)

    def draw_ground(self, screen, camera_x, camera_y):
                tile = 32
                        start_x = math.floor(camera_x / tile) * tile
                        start_y = math.floor(camera_y / tile) * tile
                        for world_y in range(start_y, start_y + 640 + tile, tile):
                                    for world_x in range(start_x, start_x + 640 + tile, tile):
                                                            screen.blit(self.grass, (world_x - camera_x, world_y - camera_y))

    def draw_objects(self, screen, camera_x, camera_y):
                for image, x, y, kind in sorted(self.objects, key=lambda item: item[2]):
                                    sx, sy = int(x - camera_x), int(y - camera_y)
                                                if -100 < sx < 740 and -120 < sy < 740:
                                                            screen.blit(image, image.get_rect(midbottom=(sx, sy + (28 if kind == "tree" else 12))))
                                                            