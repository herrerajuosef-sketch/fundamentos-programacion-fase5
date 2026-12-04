"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación 213022 - UNAD
Problema 3: Cálculo de reabastecimiento de inventario.
"""

def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a solicitar para un artículo según su stock actual
    y su stock mínimo requerido.

    Regla de negocio:
    - Si stock_actual < stock_minimo -> stock_minimo - stock_actual
    - En caso contrario -> 0
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


def mostrar_reporte_inventario(inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula la cantidad a pedir por artículo
    y muestra el informe final.
    """
    print("=" * 55)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'Artículo':<28} {'Cantidad a pedir':>18}")
    print("-" * 55)

    total_unidades_pedir = 0

    for fila in inventario:

        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad

        print(f"{nombre:<28} {cantidad:>18}")

    print("-" * 55)
    print(f"{'Total general de unidades a pedir:':<28} {total_unidades_pedir:>18}")
    print("=" * 55)


def main() -> None:
    inventario = [
        ["ART-001", "Teclado Mecánico", 8, 15],
        ["ART-002", "Mouse Inalámbrico", 25, 20],
        ["ART-003", "Monitor 24 Pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2.0", 30, 30],
        ["ART-005", "Disco SSD 1TB", 3, 12],
        ["ART-006", "Base Refrigerante", 9, 9],
    ]

    mostrar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()