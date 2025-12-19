import pygame

pygame.init()
pygame.mixer.music.load('musica.mp3.mpeg')

pygame.mixer.music.play()
pygame.event.wait()