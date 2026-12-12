import pygame
import random

def run_game(screen, clock):

    grass = pygame.image.load("assets/grass.png").convert()
    character = pygame.image.load("assets/character.png").convert_alpha()
    tree = pygame.image.load("assets/tree.png").convert_alpha()
    rock = pygame.image.load("assets/rock.png").convert_alpha()

    character = pygame.transform.scale(character, (64, 64))
    tree = pygame.transform.scale(tree, (64, 96))
    rock = pygame.transform.scale(rock, (32, 32))


    player_x = 0
    player_y = 0
    player_speed = 3

    world_size = 2000

    random.seed(10)

    objects = []

    for i in range(100):
        x = random.randint(-world_size // 2, world_size // 2)
        y = random.randint(-world_size // 2, world_size // 2)

        if random.random() < 0.65:
            objects.append((tree, x, y))
        else:
            objects.append((rock, x,y))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return True

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player_y -= player_speed

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player_y += player_speed

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player_x -= player_speed

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player_x += player_speed

        camera_x = player_x - 320
        camera_y = player_y - 320
        for y in range(0,640,16):
            for x in range(0,640,16):
                screen.blit(grass, (x,y))
        for image, x,y in objects:
            screen.blit(image, (x- camera_x, y - camera_y))
        screen.blit(character, (320,320))
        pygame.display.flip()
        clock.tick(60)
    return True