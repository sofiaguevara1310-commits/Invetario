# Fase 5 - Evaluación Final POA
# Problema 3: Auditoría de inventario y reabastecimiento
# Sofia Guevara Coronado

def calcular_pedido(stock_actual, stock_minimo):
    """
    Esta función calcula la cantidad exacta que se debe pedir
    para reabastecer un artículo.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Matriz de inventario:
# [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["A001", "Cuadernos", 12, 20],
    ["A002", "Lápices", 50, 30],
    ["A003", "Borradores", 8, 15],
    ["A004", "Marcadores", 25, 25],
    ["A005", "Carpetas", 5, 18]
]

print("LISTA DE PEDIDOS DE REABASTECIMIENTO")
print("------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad)
    print("------------------------------------")
    