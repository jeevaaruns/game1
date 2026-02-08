import pygame
import random 
pygame.init()
screen_height,screen_width=500,500
display_surface = pygame.display.set_mode((screen_height,screen_width))
pygame.display.set_caption('adding image and backround')
backround_image=pygame.transform.scale(pygame.image.load('background.jpg').convert(),(screen_height,screen_width))
dog_image=pygame.transform.scale(pygame.image.load('dog.png').convert_alpha(),(200,200))
dog_rect=dog_image.get_rect(center=(500//2,500//2-30))

def game_loop():
    clock=pygame.time.Clock()
    running=True
    while running:
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False

        display_surface.blit(backround_image,(0,0))
        display_surface.blit(dog_image,dog_rect)
        
        pygame.display.flip()
        clock.tick(30)

pygame.quit()
