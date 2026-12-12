import pygame
from game import run_game

pygame.init()

screen = pygame.display.set_mode((640,640))
pygame.display.set_caption("Echoes of the Wild")

clock = pygame.time.Clock()

title_font = pygame.font.Font(None,64)
button_font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None,28)

grass = pygame.image.load("assets/grass.png").convert()
character = pygame.image.load("assets/character.png").convert_alpha()
menu_background = pygame.image.load("assets/menu_background.png").convert()

character = pygame.transform.scale(character,(64,64))
menu_background = pygame.transform.scale(menu_background, (640,640))

player_x=288
player_y=288
player_speed=3

game_state = "menu"
menu_message = ""

new_game_button = pygame.Rect(220,270,200,50)
continue_button = pygame.Rect(220,335,200,50)
settings_button = pygame.Rect(220,400,200,50)
quit_button = pygame.Rect(220,465,200,50)
back_button = pygame.Rect(220,450,200,50)

def draw_button(text, button_rect):
    mouse_pos = pygame.mouse.get_pos()

    if button_rect.collidepoint(mouse_pos):
        color = (90,125,95)
        border_color = (235,225,175)
    else:
        color = (25,45,43)
        border_color = (130,155,125)

    pygame.draw.rect(screen,color,button_rect)
    pygame.draw.rect(screen,border_color, button_rect,3)

    text_surface = button_font.render(text, True, (245, 240,215))
    text_rect = text_surface.get_rect(center=button_rect.center)

    screen.blit(text_surface, text_rect)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
             if event.key == pygame.K_ESCAPE:
                if game_state == "game":
                    game_state = "menu"
                elif game_state == "settings":
                    game_state = "menu"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "menu":
                if new_game_button.collidepoint(event.pos):
                    if not run_game(screen, clock):
                        running = False
                    menu_message = ""
                elif continue_button.collidepoint(event.pos):
                    menu_message = "No saved games yet!"
                elif settings_button.collidepoint(event.pos):
                    game_state = "settings"
                elif quit_button.collidepoint(event.pos):
                    running = False
            elif game_state == "settings":
                if back_button.collidepoint(event.pos):
                    game_state = "menu"
    if game_state == "menu":
         screen.blit(menu_background,(0,0))

         title = title_font.render("Echoes of the Wild", True, (245, 245,195))
         title_rect = title.get_rect(center=(320,175))
         screen.blit(title,title_rect)

         draw_button("New Game", new_game_button)
         draw_button("Continue", continue_button)
         draw_button("Settings", settings_button)
         draw_button("Quit", quit_button)

         if menu_message:
            message = small_font.render(menu_message, True, (255,235,190))
            message_rect = message.get_rect(center=(320,545))
            screen.blit(message, message_rect)
    elif game_state == "settings":
        screen.blit(menu_background, (0,0))
        title = title_font.render("Settings", True, (245,235,195))
        title_rect = title.get_rect(center=(320,200))
        screen.blit(title, title_rect)

        message = small_font.render("Settings will be added later", True, (245,235,190))
        message_rect = message.get_rect(center=(320,330))
        screen.blit(message,message_rect)

        draw_button("Back", back_button)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()