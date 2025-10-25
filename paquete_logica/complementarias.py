def leer_ranking(ruta: str) -> list:
    """
    Lee el ranking desde un archivo CSV y devuelve una lista de listas: [[nombre, puntaje], ...]
    """
    ranking = []
    archivo = open(ruta, "r", encoding="utf-8")
    for linea in archivo:
        linea = linea.strip()
        if linea != "":
            datos = linea.split(",")
            nombre = datos[0]
            puntaje = int(datos[1])
            ranking.append([nombre, puntaje])
    archivo.close()
    return ranking

def formatear_tiempo(segundos: int) -> str:
    """
    Convierte una duración en segundos al formato mm:ss.
    """
    minutos = segundos // 60
    resto_segundos = segundos % 60
    return f"{minutos:02d}:{resto_segundos:02d}"

def guardar_ranking(ruta: str, nombre: str, tiempo: int) -> None:
    """
    Guarda un nuevo registro en el archivo CSV con nombre y tiempo (en segundos).
    """
    ranking = leer_ranking(ruta)
    ranking.append([nombre, tiempo])

    archivo = open(ruta, "w", encoding="utf-8")
    for registro in ranking:
        linea = registro[0] + "," + str(registro[1]) + "\n"
        archivo.write(linea)
    archivo.close()

def ordenar_ranking_bubble_sort(ranking: list) -> None:
    """
    Ordena la lista ranking de menor a mayor puntaje usando bubble sort.
    """
    n = len(ranking)
    for i in range(n):
        for j in range(0, n - i - 1):
            if ranking[j][1] > ranking[j + 1][1]:  # Menor puntaje primero
                aux = ranking[j]
                ranking[j] = ranking[j + 1]
                ranking[j + 1] = aux
    return ranking