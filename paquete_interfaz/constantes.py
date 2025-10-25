import pygame
pygame.init()
ANCHO_VENTANA = 800
ALTO_VENTANA = 600
TITULO = "Solitario"
ICONO = "./archivos/icono.png"
ICONO_CONFIGURACION = "./archivos/icono_configuracion.png"
FUENTE = pygame.font.Font("archivos/arial_press2start.ttf", 28)
FPS = 60
PALOS = ("oro", "copas", "espada", "basto")
NUMEROS = range(1, 11)


VERDE_OSCURO = 20, 30, 20
VERDE_BOTONES = 150, 200, 150
NEGRO = 0,0,0