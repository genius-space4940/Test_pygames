import pygame
pygame.init()

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
LIGHT_BLUE = (59, 188, 184)

window = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Test")

fps = pygame.time.Clock()

area = pygame.Surface((200, 300)) #площина

hitbox = pygame.Rect(0, 0, 100, 100)

font = pygame.font.SysFont('Times New Roman', 48)
font.set_bold(True)
font.set_italic(True)

text = font.render("Test", True, BLUE) #площина

game = True
while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    window.fill(LIGHT_BLUE)
    area.fill(RED)

    window.blit(area, (100, 0))
    window.blit(text, (150, 100))

    pygame.draw.rect(window, GREEN, hitbox)

    pygame.display.flip()
    fps.tick(60)

pygame.exit()
