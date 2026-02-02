def solicitar_producto():
    nombre = input("Nombre del producto: ").strip()
    precio = float(input("Precio: "))
    categoria = input("Categoria: ").strip()

    return {
        "nombre": nombre,
        "precio": precio,
        "categoria": categoria
    }
