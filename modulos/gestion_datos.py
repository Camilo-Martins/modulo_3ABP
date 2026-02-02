productos = []
ids_usados = set()
CATEGORIAS = ("Tecnologia", "Hogar", "Ropa")

def agregar_producto(producto, producto_id):
    producto["id"] = producto_id
    productos.append(producto)
    ids_usados.add(producto_id)


def listar_productos():
    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print(f"ID: {producto['id']} - {producto['nombre']} - ${producto['precio']}")


def buscar_producto(producto_id):
    for producto in productos:
        if producto["id"] == producto_id:
            return producto
    return None


def eliminar_producto(producto_id):
    global productos
    productos = [p for p in productos if p["id"] != producto_id]
    ids_usados.discard(producto_id)
