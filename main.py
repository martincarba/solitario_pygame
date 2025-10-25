from paquete_logica.funciones import *
from paquete_logica.validaciones import *
from paquete_logica.complementarias import *
from paquete_logica.interfaz import *
from paquete_interfaz.graficos import *
from paquete_interfaz.constantes import *
from paquete_interfaz.interfaz import *
import pygame
from pygame import mixer

# Rutas:
RUTA_RANKING = "archivos/ranking.csv"

# Variables para el juego:
bases = {
    "oro": [], "copas": [], "espadas": [], "bastos": []
}

ejecutar = True
estado = "menu"

# Inicializar pygame y ventana solo una vez
pygame.init()
ventana = inicializar_pygame(ANCHO_VENTANA, ALTO_VENTANA, TITULO, ICONO)
mixer.music.load("archivos/song.mp3")
mixer.music.set_volume(0.4)
mixer.music.play(-1)

# Variables para botones del menú (se usan para detección de clicks)
ancho_boton = 400
alto_boton = 80
x_boton = ventana.get_width() // 2 - ancho_boton // 2

boton_jugar = pygame.Rect(x_boton, 200, ancho_boton, alto_boton)
boton_ranking = pygame.Rect(x_boton, 300, ancho_boton, alto_boton)
x_config = ventana.get_width() - 20 - 60
y_config = ventana.get_height() - 20 - 60
boton_configuracion = pygame.Rect(x_config, y_config, 60, 60)

# Variables para botones config (se actualizarán en cada dibujo)
boton_menos = None
boton_mas = None
boton_salir = None

while ejecutar:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutar = False

        if estado == "menu":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                mouse_pos = evento.pos
                if boton_configuracion.collidepoint(mouse_pos):
                    estado = "config"
                elif boton_ranking.collidepoint(mouse_pos):
                    estado = "ranking"
                elif boton_jugar.collidepoint(mouse_pos):
                    estado = "juego"

        elif estado == "config":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                mouse_pos = evento.pos
                vol = mixer.music.get_volume()
                if boton_mas and boton_mas.collidepoint(mouse_pos):
                    mixer.music.set_volume(min(vol + 0.10, 1.0))
                elif boton_menos and boton_menos.collidepoint(mouse_pos):
                    mixer.music.set_volume(max(vol - 0.10, 0.0))
                elif boton_salir and boton_salir.collidepoint(mouse_pos):
                    estado = "menu"

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                corriendo = False
            elif estado == "ranking":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    estado = "menu"


            elif estado == "juego":
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                    estado = "menu"
                    # Aquí iría el manejo de eventos específicos del juego

    # Dibujar según estado
    if estado == "menu":
        ventana.fill(VERDE_OSCURO)

        # Cargar y dibujar la imagen del menú
        icono_menu = pygame.image.load("archivos/icono_menu.png")
        ancho_menu = 300
        alto_menu = int(icono_menu.get_height() * (ancho_menu / icono_menu.get_width()))
        icono_menu = pygame.transform.scale(icono_menu, (ancho_menu, alto_menu))
        x_menu = ventana.get_width() // 2 - ancho_menu // 2
        y_menu = 20
        ventana.blit(icono_menu, (x_menu, y_menu))

        # Dibujar botones usando tus funciones
        crear_boton(ventana, "Jugar", FUENTE, boton_jugar.x, boton_jugar.y, ancho_boton, alto_boton, NEGRO, VERDE_BOTONES)
        crear_boton(ventana, "Ver Ranking", FUENTE, boton_ranking.x, boton_ranking.y, ancho_boton, alto_boton, NEGRO, VERDE_BOTONES)
        crear_boton_imagen(ventana, ICONO_CONFIGURACION, VERDE_BOTONES, boton_configuracion.x, boton_configuracion.y, [60, 60])

    elif estado == "config":
        # Dibujar configuración y obtener botones para detectar clicks
        boton_menos, boton_mas, boton_salir, boton_volumen = mostrar_configuracion(ventana, VERDE_OSCURO, FUENTE)

    elif estado == "ranking":
        ventana.fill(VERDE_OSCURO)
        mostrar_ranking(ventana, RUTA_RANKING, FUENTE)

    elif estado == "juego":
        ventana.fill(VERDE_OSCURO)
        from paquete_interfaz.graficos import mostrar_columnas_repartidas
        mostrar_columnas_repartidas(ventana)

    pygame.display.flip()
    pygame.time.Clock().tick(60)

pygame.quit()
