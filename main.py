from servicios.inventario import Inventario

def main():
    inventario = Inventario()

    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Mostrar productos")
        print("2. Calcular valor total")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            productos = inventario.listar_productos()
            if not productos:
                print("⚠ No hay productos en el inventario.")
            else:
                print("\n--- LISTA DE PRODUCTOS ---")
                for producto in productos:
                    print(f"ID: {producto.id}")
                    print(f"Nombre: {producto.nombre}")
                    print(f"Precio: ${producto.precio}")
                    print(f"Cantidad: {producto.cantidad}")
                    print("--------------------------")

        elif opcion == "2":
            total = inventario.calcular_valor_total()
            print(f"\n💰 Valor total del inventario: ${total:.2f}")

        elif opcion == "3":
            print("👋 Saliendo del sistema...")
            break

        else:
            print("❌ Opción no válida.")

if __name__ == "__main__":
    main()