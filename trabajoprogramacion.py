# Matriz del menú
menu = [
    ["Hamburguesa", "Comida", 18000],
    ["Pizza", "Comida", 25000],
    ["Coca Cola", "Bebida", 12000],
    ["Jugo Natural", "Bebida", 15000],
    ["Helado", "Postre", 8000],
    ["Café", "Bebida", 7000]
]

# Categoría y umbral
categoria_objetivo = "Bebida"
umbral_precio = 10000

# Función para calcular precio final
def calcular_precio_final(categoria, precio):

    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final

# Mostrar resultados
print("PROMOCIONES DEL MENU\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base:", precio_base)
    print("Precio final:", precio_final)
    print("------------------------")