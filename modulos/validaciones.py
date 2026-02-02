CATEGORIAS = ("Tecnologia", "Hogar", "Ropa")


def validar_precio(precio):
    return precio > 0


def validar_categoria(categoria):
    return categoria in CATEGORIAS


def validar_id_unico(producto_id, ids_existentes):
    return producto_id not in ids_existentes
