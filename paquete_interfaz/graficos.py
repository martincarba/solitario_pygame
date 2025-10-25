
import pygame
from pygame import mixer
from paquete_logica.complementarias import *
from .constantes import *

def crear_boton_imagen(ventana, imagen_ruta, color_rect, x, y, tamaño):
    """
    Dibuja un botón usando una imagen en la posición indicada,
    con la opción de cambiar su tamaño.
    Retorna el rectángulo del botón para detección de colisiones.
    """
    icono = pygame.image.load(imagen_ruta)
    icono = pygame.transform.scale(icono, tamaño)
    ancho, alto = tamaño
    rect = pygame.Rect(x, y, ancho, alto)
    pygame.draw.rect(ventana, color_rect, rect, border_radius=10)
    ventana.blit(icono, (x, y))
    return rect

def crear_boton(
    ventana: pygame.Surface,
    mensaje: str,
    fuente: pygame.font.Font,
    x: int,
    y: int,
    ancho: int,
    alto: int,
    color_texto: tuple,
    color_rect: tuple,
) -> pygame.Rect:
    """
    Dibuja un botón con sombra, fondo y texto centrado.
    Retorna el rectángulo para detección de colisiones.
    """
    rect = pygame.Rect(x, y, ancho, alto)

    # Sombra desplazada
    sombra = rect.move(8, 8)
    pygame.draw.rect(ventana, (50, 50, 50), sombra, border_radius=10)

    # Fondo del botón
    pygame.draw.rect(ventana, color_rect, rect, border_radius=10)

    # Texto centrado
    texto = fuente.render(mensaje.upper(), True, color_texto)
    texto_rect = texto.get_rect(center=rect.center)
    ventana.blit(texto, texto_rect)

    return rect

def dibujar_texto(
    ventana: pygame.Surface,
    mensaje: str,
    fuente: pygame.font.Font,
    color_texto: tuple,
    x: int,
    y: int,
):
    texto = fuente.render(mensaje, True, color_texto)
    texto_rect = texto.get_rect()

    ventana.blit(texto, (x, y))
    return texto_rect


def inicializar_pygame(ancho: int, alto: int, titulo: str, icono: str) -> tuple:
    """
    Inicializa pygame y crea la ventana principal.
    Retorna:
        pygame.Surface: La ventana principal creada.
    """
    pygame.init()
    mixer.init()
    
    ventana = pygame.display.set_mode((ancho, alto), pygame.RESIZABLE)
    icono_ = pygame.image.load(icono) 
    pygame.display.set_icon(icono_)
    pygame.display.set_caption(titulo)

    return ventana

def mostrar_ranking(ventana, ruta, color):
    """
    Muestra el ranking en pantalla usando los datos del archivo CSV.
    Reemplaza el texto de 'ESC' por un botón SALIR real con crear_boton.
    """
    fuente = FUENTE
    corriendo = True
    ranking = leer_ranking(ruta)
    ordenar_ranking_bubble_sort(ranking)

    while corriendo:
        ventana.fill(color)

        # Título
        titulo = fuente.render("RANKING", True, (255, 255, 255))
        ventana.blit(titulo, (ventana.get_width() // 2 - titulo.get_width() // 2, 40))

        # Mostrar los primeros 10 registros
        for i, fila in enumerate(ranking[:10]):
            nombre = fila[0]
            segundos = fila[1]
            tiempo_formateado = formatear_tiempo(segundos)
            texto = fuente.render(f"{i + 1}. {nombre} - {tiempo_formateado}", True, (255, 255, 255))
            ventana.blit(texto, (ventana.get_width() // 2 - texto.get_width() // 2, 100 + i * 40))

        # Botón salir visual
        ancho_boton = 160
        alto_boton = 60
        x_boton = ventana.get_width() // 2 - ancho_boton // 2
        y_boton = ventana.get_height() - alto_boton - 40

        boton_salir = crear_boton(
            ventana, "SALIR", x_boton, y_boton, ancho_boton, alto_boton,
            (255, 255, 255), (200, 0, 0)
        )

        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                corriendo = False
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_salir.collidepoint(evento.pos):
                    corriendo = False

