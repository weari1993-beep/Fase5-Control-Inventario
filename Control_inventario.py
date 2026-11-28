
# Programa para revisar el inventario de productos

# Lista de productos
inventario = [
    [1, "Arroz", 5, 15],
    [2, "Leche", 12, 10],
    [3, "Azucar", 4, 10],
    [4, "Aceite", 8, 12],
    [5, "Cafe", 15, 10]
]

# Funcion para saber cuantos productos hacen falta
def revisar_stock(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0


# Mostrar informacion de los productos
print("CONTROL DE INVENTARIO")
print("--------------------------")

for producto in inventario:
    codigo = producto[0]
    nombre = producto[1]
    stock = producto[2]
    minimo = producto[3]

    faltante = revisar_stock(stock, minimo)

    print("Producto:", nombre)
    print("Codigo:", codigo)
    print("Stock actual:", stock)
    print("Stock minimo:", minimo)
    print("Cantidad que se debe pedir:", faltante)

    if faltante > 0:
        print("Se necesita comprar mas productos")
    else:
        print("Hay suficiente inventario")

    print("--------------------------")

print("Fin del programa")
