import pygame
import sys
pygame.init()
window = pygame.display.set_mode((1000,1000))
pygame.display.set_caption("My house")
WHITE = (255,255,255)
BLACK = (0,0,0)
PURPLE = (255,0,255)
BLUE = (0,0,255)
CYAN = (0,255,255)
GREEN = (0,255,0)
window.fill(WHITE)
sky_start_y = 0
sky_height = 400
pygame.draw.rect(window, CYAN, (0, sky_start_y, 1000, sky_height))
pygame.display.update()


# Draw house base (walls)
pygame.draw.rect(window,BLACK,(100,250,200,150))
# Draw roof (triangle)
roof_points = [(100,250),(200,100),(300,250)]
pygame.draw.polygon(window,PURPLE,roof_points)
# Draw door
pygame.draw.rect(window,BLUE,(175,300,50,100))
# Draw window
pygame.draw.rect(window,WHITE,(130,280,40,40))
pygame.display.update()


grass_start_y = 400
grass_height = 600
pygame.draw.rect(window, GREEN, (0, grass_start_y, 1000, grass_height))
pygame.display.update()     









# Event loop to keep window open    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
sys.exit()

