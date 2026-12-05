"""
Fase 5 - Evaluación Final POA
Problema 3: Determinación de reabastecimiento de inventario.
Formato de entrada: [Código, Nombre, Stock actual, Stock mínimo requerido]
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a pedir según la lógica de negocio:
    - Si stock_actual < stock_minimo: stock_minimo - stock_actual
    - En caso contrario: 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def obtener_lista_reabastecimiento(inventario: list) -> list:
    """
    Recorre la matriz de inventario y construye una lista de tuplas
    con (nombre_articulo, cantidad_a_pedir).
    """
    lista_pedidos = []
    for articulo in inventario:
        # articulo[0]: Código | articulo[1]: Nombre
        # articulo[2]: Stock actual | articulo[3]: Stock mínimo requerido
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        lista_pedidos.append((nombre, cantidad_pedir))

    return lista_pedidos


def mostrar_resultados(lista_pedidos: list) -> None:
    """Imprime en consola el nombre de cada artículo y la cantidad a solicitar."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for nombre, cantidad in lista_pedidos:
        print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad}")


def main() -> None:
    # Matriz con al menos 5 artículos: [Código, Nombre, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["ART-001", "Teclado Mecánico", 8, 15],
        ["ART-002", "Mouse Inalámbrico", 25, 20],
        ["ART-003", "Monitor 24 Pulgadas", 10, 10],
        ["ART-004", "Cable HDMI 2.0", 3, 18],
        ["ART-005", "Disco SSD 1TB", 6, 12],
        ["ART-006", "Base Refrigerante", 14, 10],
    ]

    pedidos = obtener_lista_reabastecimiento(matriz_inventario)
    mostrar_resultados(pedidos)


if __name__ == "__main__":
    main()