from .funciones import *
from .validaciones import *
from .complementarias import *

def mostrar_menu_principal() -> None:
    """
    Print del menú principal.
    """
    print("Opciones: ")
    print("1. Jugar. ")
    print("2. Ver ranking. ")
    print("3. Configuración. ")
    print("4. Salir. ")

def mostrar_estado_juego(estado_juego: list) -> None:
    """
    Muestra el estado completo del juego.
    """
    reservas = estado_juego[0][0]
    descartes = estado_juego[0][1]
    bases = estado_juego[0][2]
    columnas = estado_juego[1]

    print("\nEstado actual de las columnas:\n")
    for i, columna in enumerate(columnas):
        print(f"Columna {i + 1}:")
        for carta in columna:
            if carta["visible"]:
                print(f"  {carta['numero']} de {carta['palo']}")
            else:
                print("  -")
        print("")

    # Mostrar reserva
    print(f"Cartas disponibles en reserva: {len(reservas)}")

    # Mostrar descarte
    print("Descarte:")
    if descartes:
        carta = descartes[-1]
        if carta["visible"]:
            print(f"  Carta superior: {carta['numero']} de {carta['palo']}")
        else:
            print("  Carta superior: -")
    else:
        print("  Descarte vacío.")
    print("")

    # Mostrar bases
    print("Bases:")
    for palo, cartas_base in bases.items():
        if cartas_base:
            ult_carta = cartas_base[-1]
            print(f"  {palo.capitalize()}: {ult_carta['numero']} de {ult_carta['palo']}")
        else:
            print(f"  {palo.capitalize()}: (vacío)")
    print("")

def menu_mover() -> None:
    """
    Muestra el menú para mover cartas.
    """
    print("Opciones: ")
    print("1. Mover entre columnas.")
    print("2. Mover de columna a la base.")
    print("3. Robar carta de la reserva.")
    print("4. Mover del descarte a una columna.")
    print("5. Mover del descarte a una base.")

def mover(estado_juego: list) -> None:

    """
    Muestra el menú de acciones posibles al usuario, pide una opción y ejecuta la acción.
    """

    menu_mover()

    opcion = pedir_dato_validado("Ingrese su opción: ","1","5")

    reservas = estado_juego[0][0]
    descartes = estado_juego[0][1]
    bases = estado_juego[0][2]
    columnas = estado_juego[1]

    match opcion:
        case 1:
            origen = pedir_dato_validado("Ingrese la columna de origen: ","1","7") -1
            destino = pedir_dato_validado("Ingrese el destino: ","1","7") -1
            mover_entre_columnas(columnas,origen,destino)
        case 2:
            origen = pedir_dato_validado("Ingrese la columna de origen: ","1","7") -1
            mover_columna_a_base(columnas, bases, origen)
        case 3:
            robar_carta(reservas, descartes)
        case 4:
            mover_descarte_a_columna(descartes, columnas)
        case 5:
            mover_descarte_a_base(descartes, bases)

def mostrar_ranking(ruta: str) -> None:
    """
    Muestra el ranking ordenado de menor a mayor tiempo (mejor jugador primero).
    """
    ranking = leer_ranking(ruta)

    if len(ranking) == 0:
        print("No hay registros en el ranking.")
        return

    ranking = ordenar_ranking_bubble_sort(ranking)

    print("\n🏆 RANKING DE JUGADORES 🏆")
    for i in range(len(ranking)):
        registro = ranking[i]  # ← esto es lo que te faltaba
        print(str(i + 1) + ". " + registro[0] + " - " + formatear_tiempo(registro[1]) + " (tiempo)")
