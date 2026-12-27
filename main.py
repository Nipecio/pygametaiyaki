import asyncio
import pygame
from game import run_game

pygame.init()

WIDTH, HEIGHT = 640, 640
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Echoes of the Wild")
CLOCK = pygame.time.Clock()

TITLE_FONT = pygame.font.Font(None, 76)
SUB_FONT = pygame.font.Font(None, 27)
BUTTON_FONT = pygame.font.Font(None, 34)
SMALL_FONT = pygame.font.Font(None, 23)


def draw_text(surface, text, font, color, center):
        image = font.render(text, True, color)
            surface.blit(image, image.get_rect(center=center))


def draw_button(surface, rect, text, mouse_pos):
          hovered = rect.collidepoint(mouse_pos)
              fill = (48, 77, 65) if hovered else (25, 43, 39)
              border = (207, 207, 151) if hovered else (105, 139, 111)
              pygame.draw.rect(surface, fill, rect, border_radius=8)
              pygame.draw.rect(surface, border, rect, 2, border_radius=8)
              draw_text(surface, text, BUTTON_FONT, (242, 239, 211), rect.center)


async def main():
           try:
                          background = pygame.image.load("assets/menu_background.png").convert()
                                  background = pygame.transform.scale(background, (WIDTH, HEIGHT))
           except (pygame.error, FileNo tFoundError):
                           background = pygame.Surface((WIDTH, HEIGHT))
                                   background.fill((20, 37, 34))

    buttons = {
                    "new": pygame.Rect(210, 300, 220, 52),
                            "controls": pygame.Rect(210, 370, 220, 52),
                                    "quit": pygame.Rect(210, 440, 220, 52),
                                        }
    state = "menu"
    message = ""
    running = True

    while running:
                for event in pygame.event.get():
                                    if event.type == pygame.QUIT:
                                                            running = False

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if state == "controls":
                            state = "menu"

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "menu":
                            if buttons["new"].collidepoint(event.pos):
                                                            result = await run_game(SCREEN, CLOCK)
                                                                                    if result is False:
                                                                                                running = False
                                                                                                                        message = ""
                                                                                    elif buttons["controls"].collidepoint(event.pos):
                                                                                            state = "controls"
                                                                                    elif buttons["quit"].collidepoint(event.pos):
                                                                                            running = False
                                                                                    elif state == "controls":
                                                                                        state = "menu"

        SCREEN.blit(background, (0, 0))
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((5, 15, 13, 115))
        SCREEN.blit(shade, (0, 0))

        if state == "menu":
                    draw_text(SCREEN, "ECHOES", TITLE_FONT, (239, 238, 194), (320, 175))
                                draw_text(SCREEN, "OF THE WILD", SUB_FONT, (190, 211, 174), (320, 222))
                                pygame.draw.line(SCREEN, (139, 164, 125), (235, 248), (405, 248), 2)
                                for rect, label in [
                                                        (buttons["new"], "NEW GAME"),
                                                                        (buttons["controls"], "HOW TO PLAY"),
                                                                                        (buttons["quit"], "QUIT"),
                                                                                                    ]:
                                            draw_button(SCREEN, rect, label, pygame.mouse.get_pos())
                                                        if message:
                                                                    draw_text(SCREEN, message, SMALL_FONT, (255, 225, 180), (320, 535))
                                                        else:
                                                                draw_text(SCREEN, "HOW TO PLAY", TITLE_FONT, (239, 238, 194), (320, 180))
                                                                            controls = [
                                                                                                    "WASD / Arrow keys  -  Move",
                                                                                                                    "SPACE  -  Swing your weapon",
                                                                                                                                    "ESC  -  Return to the main menu",
                                                                                                                                                    "",
                                                                                                                                                                    "Slimes will chase you when they get close.",
                                                                                                                                                                                    "Face an enemy and get within range to hit it.",
                                                                                                                                                                                                ]
                                                                            for i, line in enumerate(controls):
                                                                                        draw_text(SCREEN, line, SUB_FONT, (231, 233, 207), (320, 280 + i * 38))
                                                                                                    draw_button(SCREEN, pygame.Rect(210, 510, 220, 52), "BACK", pygame.mouse.get_pos())

        pygame.display.flip()
        CLOCK.tick(60)
        await asyncio.sleep(0)

    pygame.quit()


if __name__ == "__main__":
            asyncio.run(main())
            