import pygame
from .graficos import *
from pygame import mixer

def mostrar_configuracion(ventana: pygame.Surface,
                          color_fondo: tuple,
                          fuente: pygame.font.Font):
    ancho, alto = ventana.get_size()

    boton_ancho, boton_alto = 80, 80
    volumen_ancho = 160
    espacio = 20
    total_ancho = boton_ancho * 2 + volumen_ancho + espacio * 2
    inicio_x = (ancho - total_ancho) // 2
    y_centro = alto // 2  
    x_centro = ancho // 2
    ventana.fill(color_fondo)
    dibujar_texto(ventana, "Volumen", fuente, (255, 255, 255), x_centro - 100, y_centro - 50)
    volumen_porcentaje = f"{int(mixer.music.get_volume() * 100)}%"

    boton_menos = crear_boton(
        ventana, "-", fuente, inicio_x, y_centro,
        boton_ancho, boton_alto, (0, 0, 0), (0, 200, 0))
    
    boton_volumen = crear_boton(
        ventana, volumen_porcentaje, fuente,
        inicio_x + boton_ancho + espacio, y_centro,
        volumen_ancho, boton_alto, (255, 255, 255), (0, 150, 0))
    
    boton_mas = crear_boton(
        ventana, "+", fuente,
        inicio_x + boton_ancho + volumen_ancho + espacio * 2, y_centro,
        boton_ancho, boton_alto, (0, 0, 0), (0, 200, 0))
    
    boton_salir = crear_boton(
        ventana, "SALIR", fuente,
        ancho // 2 - 80, y_centro + boton_alto + 40,
        160, 60, (255, 255, 255), (200, 0, 0))

    return boton_menos, boton_mas, boton_salir, boton_volumen

def mostrar_ranking(ventana, ruta_ranking, fuente):
    """
    Dibuja el ranking en pantalla usando Pygame.
    """
    ventana.fill((20, 30, 20))  # fondo verde oscuro

    # Leer y ordenar ranking
    ranking = leer_ranking(ruta_ranking)
    ordenar_ranking_bubble_sort(ranking)

    # Título
    titulo = fuente.render("Ranking", True, (255, 255, 255))
    ventana.blit(titulo, (ventana.get_width() // 2 - titulo.get_width() // 2, 30))

    # Mostrar registros
    y_inicial = 100
    for i, (nombre, puntaje) in enumerate(ranking[:10]):  # solo muestra los 10 mejores
        texto = fuente.render(f"{i+1}. {nombre} - {formatear_tiempo(puntaje)}", True, (255, 255, 255))
        ventana.blit(texto, (80, y_inicial + i * 40))

    # Botón para volver
    texto_volver = fuente.render("Presiona ESC para volver al menú", True, (200, 200, 200))
    ventana.blit(texto_volver, (80, ventana.get_height() - 60))
