"""Laberinto con búsqueda en anchura."""

import argparse
from collections import deque


LABERINTO = (
    "S...E",
    ".###.",
    ".....",
    "##.##",
    ".....",
)

LABERINTO_BLOQUEADO = (
    "S..#E",
    ".####",
    ".....",
    "##.##",
    ".....",
)

MOVIMIENTOS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def buscar_ruta(laberinto, inicio, salida):
    """Devuelve la ruta mínima, o None si la salida es inaccesible."""
    filas, columnas = len(laberinto), len(laberinto[0])
    pendientes = deque([inicio])
    anterior = {inicio: None}

    while pendientes:
        actual = pendientes.popleft()
        if actual == salida:
            ruta = []
            while actual is not None:
                ruta.append(actual)
                actual = anterior[actual]
            return list(reversed(ruta))

        fila, columna = actual
        for df, dc in MOVIMIENTOS:
            f, c = fila + df, columna + dc
            vecina = (f, c)
            if not (0 <= f < filas and 0 <= c < columnas):
                continue
            if laberinto[f][c] == "#" or vecina in anterior:
                continue

            # Guardamos de dónde venimos y evitamos encolar la casilla otra vez.
            anterior[vecina] = actual
            pendientes.append(vecina)

    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bloqueado",
        action="store_true",
        help="Usa el laberinto con la salida bloqueada.",
    )
    args = parser.parse_args()
    laberinto = LABERINTO_BLOQUEADO if args.bloqueado else LABERINTO
    posiciones = {
        celda: (f, c)
        for f, fila in enumerate(laberinto)
        for c, celda in enumerate(fila)
        if celda in ("S", "E")
    }

    print("Laberinto original")
    for fila in laberinto:
        print(" ".join(fila))

    ruta = buscar_ruta(laberinto, posiciones["S"], posiciones["E"])
    if ruta is None:
        print("\nNo hay camino hasta la salida.")
        return

    tablero_resuelto = [list(fila) for fila in laberinto]
    for f, c in ruta[1:-1]:
        tablero_resuelto[f][c] = "*"

    print("\nRuta más corta")
    for fila in tablero_resuelto:
        print(" ".join(fila))
    print(f"Movimientos: {len(ruta) - 1}")


if __name__ == "__main__":
    main()
