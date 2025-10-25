from .validaciones import *
import random

def crear_mazo(palos:list, numeros:list) -> list:
    """
    Crea una lista con todas las cartas de la baraja española (48 cartas).
    Cada carta es un diccionario con 'numero', 'palo' y 'visible'.
    """

    mazo = []

    for palo in palos:
        for numero in numeros:
            carta = {
                "numero": numero,
                "palo": palo,
                "visible": False
            }
            mazo.append(carta)

    return mazo

def mezclar_mazo(mazo:list) -> list:
    """
    Mezcla el mazo con la función de random ".shuffle".
    """
    random.shuffle(mazo)

    return mazo

def repartir_mazo(mazo: list, bases: dict) -> list:
    """
    Reparte el mazo en las columnas y reservas, retorna la matriz "estado_juego"
    """
    columnas = []

    # Repartir cartas en columnas (1 en col1, 2 en col2, ..., 7 en col7)
    for i in range(1, 8):
        columna_actual = []
        for j in range(i):
            carta = mazo.pop(0)
            if j == i - 1:
                carta["visible"] = True
            else:
                carta["visible"] = False

            columna_actual.append(carta)
        columnas.append(columna_actual)

    reservas = mazo # Cartas restantes

    descartes = []

    # Fila superior: reservas + bases (en orden específico)
    fila_superior = [reservas,descartes, bases]

    # Estado final del juego
    estado_juego = [fila_superior, columnas]

    return estado_juego

def mover_cartas(origen:list, destino:list) -> None:
    """
    Función base para mover cartas.
    """
    ultima_carta = origen.pop()
    destino.append(ultima_carta)

def mover_entre_columnas(columnas: list, origen: int, destino: int) -> None:
    subcolumna = obtener_subcolumna_valida(columnas[origen])
    if not subcolumna:
        print("No hay cartas visibles apiladas correctamente para mover.")
        return

    print(f"Cartas disponibles para mover desde la columna {origen + 1}:")
    i = 1
    for carta in subcolumna:
        print(f"{i}. {carta['numero']} de {carta['palo']}")
        i += 1

    cantidad = int(input(f"¿Cuántas cartas querés mover? (1 a {len(subcolumna)}): "))
    if cantidad < 1 or cantidad > len(subcolumna):
        print("Cantidad inválida.")
        return

    cartas_a_mover = subcolumna[-cantidad:]
    carta_superior = cartas_a_mover[0]

    if not columnas[destino] or (
        carta_superior["numero"] == columnas[destino][-1]["numero"] - 1 and
        carta_superior["palo"] != columnas[destino][-1]["palo"]
    ):
        for _ in range(cantidad):
            carta = columnas[origen].pop(-cantidad)
            columnas[destino].append(carta)
            cantidad -= 1
        if columnas[origen]:
            columnas[origen][-1]["visible"] = True
    else:
        print("No se puede apoyar esa carta en la columna destino.")

def mover_columna_a_base(columnas: list, bases: dict, origen: int) -> None:
    """
    Intenta mover la última carta visible de la columna indicada a su base correspondiente.
    """
    if not columnas[origen]:
        print("No hay cartas en esa columna.")
        return

    if puede_mover_a_base(columnas[origen], bases):
        carta = columnas[origen][-1]
        mover_cartas(columnas[origen], bases[carta["palo"]])
        if columnas[origen]:
            columnas[origen][-1]["visible"] = True
    else:
        print("Esa carta no puede ir a la base.")

def robar_carta(reservas: list, descartes: list) -> None:
    """
    Roba la ultima carta de la reserva y la envia al descarte, si la reserva esta vacia,
    se da vuelta el descarte y se mandan las cartas a la reserva nuevamente.
    """
    if reservas:
        reservas[-1]["visible"] = True
        mover_cartas(reservas, descartes)
    else:
        descartes.reverse()
        reservas.extend(descartes)
        descartes.clear()
        for carta in reservas:
            carta["visible"] = False

def mover_descarte_a_columna(descartes: list, columnas: list) -> None:
    """
    Intenta mover la carta del descarte a una columna.
    """
    destino = pedir_dato_validado("Ingrese la columna de destino (1/7): ","1","7") - 1

    if descartes and puede_mover_a_columna(descartes, columnas[destino]):
        mover_cartas(descartes, columnas[destino])
    else:
        print("No se puede mover esa carta del descarte a la columna.")

def mover_descarte_a_base(descartes: list, bases: dict) -> None:
    """
    Intenta mover la carta del descarte a una base.
    """
    if descartes:
        carta = descartes[-1]
        base = bases[carta["palo"]]
        if not base and carta["numero"] == 1:
            mover_cartas(descartes, base)
        elif base and carta["numero"] == base[-1]["numero"] + 1:
            mover_cartas(descartes, base)
        else:
            print("No se puede mover esa carta a la base.")
    else:
        print("No hay cartas en el descarte.")
