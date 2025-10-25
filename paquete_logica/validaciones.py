def puede_mover_a_columna(columna_origen: list, columna_destino: list) -> bool:
    """
    Verifica si se puede mover la última carta de la columna_origen
    sobre la columna_destino siguiendo las reglas del solitario.
    """
    if not columna_origen:
        return False

    if not columna_origen[-1]["visible"]:
        return False

    if not columna_destino:
        return True 
    
    return (
        columna_origen[-1]["numero"] == columna_destino[-1]["numero"] - 1 and
        columna_origen[-1]["palo"] != columna_destino[-1]["palo"]
    )

def puede_mover_a_base(columna: list, bases: dict) -> bool:
    """
    Verifica si la última carta visible de la columna puede ir a su base correspondiente.

    """
    if not columna:
        return False

    carta = columna[-1]

    if not carta["visible"]:
        return False

    base = bases[carta["palo"]]

    if not base:
        return carta["numero"] == 1

    return carta["numero"] == base[-1]["numero"] + 1

def obtener_subcolumna_valida(columna: list) -> list:
    """
    Verifica si se pueden mover varias cartas de una misma columna, siguiendo
    las reglas del solitario.
    """
    subcolumna = []
    # Encontrar todas las cartas visibles consecutivas en secuencia válida
    for i in range(len(columna)-1, -1, -1):
        carta = columna[i]
        if not carta["visible"]:
            break
        if not subcolumna:  # Primera carta visible
            subcolumna.append(carta)
        else:
            # Verificar si la carta actual es inmediatamente superior con palo diferente
            if (carta["numero"] == subcolumna[-1]["numero"] + 1 and 
                carta["palo"] != subcolumna[-1]["palo"]):
                subcolumna.append(carta)
            else:
                break
    return list(reversed(subcolumna))

def juego_ganado(estado_juego: list) -> bool:
    """
    Verifica si el jugador ganó, todas las cartas están en las bases.
    """
    bases = estado_juego[0][2]
    
    total_en_bases = sum(len(pila) for pila in bases.values())
    
    return total_en_bases == 48

def validar_rango_ascii(numero: str, 
                        minimo: str, 
                        maximo: str) -> bool:
    """
    Función que valida rango, recibe variables str y devuelve
    un booleano.
    """
    if minimo <= numero <= maximo and len(numero) == 1:
        return True
    else:
        return False
    
def pedir_dato_validado(mensaje: str, minimo: str, maximo: str) -> str:
    """
    Pide al usuario un dato de un solo carácter dentro de un rango (por ejemplo: '1' a '7').
    Usa validar_rango_ascii() para validar la entrada.

    Retorna:
    - La entrada válida del usuario como string.
    """
    while True:
        dato = input(mensaje)
        if validar_rango_ascii(dato, minimo, maximo):
            dato = int(dato)
            return dato
        else:
            print(f"Entrada inválida. Debe ser una sola tecla entre '{minimo}' y '{maximo}'.")
