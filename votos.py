# Proyecto de cálculo de votos - Método D'Hondt
from fractions import Fraction

NUM_ESCAÑOS = 4
UMBRAL = 3


def pedir_votos(mensaje):
    """Solicita un número entero de votos mayor o igual que cero."""
    while True:
        try:
            votos = int(input(mensaje))
            if votos >= 0:
                return votos
        except ValueError:
            pass
        print("Error: introduce un número entero no negativo.")


def calcular_escanos(votos):
    """Distribuye los escaños entre los partidos mediante D'Hondt."""
    total = sum(votos.values())
    escanos = {partido: 0 for partido in votos}
    cocientes = []

    if total == 0:
        return escanos

    # Solo participan los partidos que superan el 3 %.
    # Se utilizan enteros para evitar errores de redondeo.
    for partido, cantidad in votos.items():
        if cantidad * 100 > total * UMBRAL:
            for divisor in range(1, NUM_ESCAÑOS + 1):
                cociente = Fraction(cantidad, divisor)
                cocientes.append((partido, cociente, cantidad))

    # Ordenar por cociente y, en caso de empate, por votos totales.
    # Si también coinciden los votos, se mantiene el orden A, B, C.
    cocientes.sort(key=lambda dato: (dato[1], dato[2]), reverse=True)

    # Asignar un escaño por cada uno de los cuatro mayores cocientes.
    for partido, cociente, cantidad in cocientes[:NUM_ESCAÑOS]:
        escanos[partido] += 1

    return escanos


def main():
    print("=== REPARTO DE ESCAÑOS - MÉTODO D'HONDT ===\n")

    votos = {
        "A": pedir_votos("Introduce los votos del partido A: "),
        "B": pedir_votos("Introduce los votos del partido B: "),
        "C": pedir_votos("Introduce los votos del partido C: ")
    }
    blancos = pedir_votos("Introduce los votos en blanco: ")

    # Los votos en blanco no forman parte del cálculo de esta práctica.
    total = sum(votos.values())
    print(f"\nTotal de votos de los partidos: {total}")
    print(f"Total de votos registrados: {total + blancos}")
    print("\n--- PORCENTAJES ---")
    for partido, cantidad in votos.items():
        porcentaje = cantidad * 100 / total if total > 0 else 0
        participa = total > 0 and cantidad * 100 > total * UMBRAL
        estado = "Participa" if participa else "Excluido"
        print(f"Partido {partido}: {porcentaje:.2f} % - {estado}")

    escanos = calcular_escanos(votos)

    print("\n--- RESULTADO FINAL ---")
    for partido, cantidad in escanos.items():
        unidad = "escaño" if cantidad == 1 else "escaños"
        print(f"Partido {partido}: {cantidad} {unidad}")
    print(f"Votos en blanco: {blancos}")
    print(f"Total de escaños asignados: {sum(escanos.values())}")

    if total == 0:
        print("No se pueden repartir escaños porque ningún partido tiene votos.")


if __name__ == "__main__":
    main()
