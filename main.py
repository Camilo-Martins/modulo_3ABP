from modulos.datos_basicos import solicitar_producto
from modulos.validaciones import validar_precio, validar_categoria, validar_id_unico
from modulos.gestion_datos import (
    agregar_producto,
    listar_productos,
    buscar_producto,
    eliminar_producto,
    ids_usados
)
from modulos.menu import mostrar_menu


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                producto_id = int(input("ID del producto: "))

                if not validar_id_unico(producto_id, ids_usados):
                    print("ID ya existente.")
                    continue

                producto = solicitar_producto()

                if not validar_precio(producto["precio"]):
                    print("Precio inválido.")
                    continue

                if not validar_categoria(producto["categoria"]):
                    print("Categoría inválida.")
                    continue

                agregar_producto(producto, producto_id)
                print("Producto agregado correctamente.")

            except ValueError:
                print("Entrada inválida.")

        elif opcion == "2":
            listar_productos()

        elif opcion == "3":
            producto_id = int(input("ID a buscar: "))
            producto = buscar_producto(producto_id)

            if producto:
                print(producto)
            else:
                print("Producto no encontrado.")

        elif opcion == "4":
            producto_id = int(input("ID a eliminar: "))
            eliminar_producto(producto_id)
            print("Producto eliminado.")

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
