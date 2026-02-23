import json
import os
from modelos.producto import Producto


class Inventario:

    def __init__(self, archivo="datos/inventario.json"):
        self.productos = {}
        self.archivo = archivo
        self.cargar_archivo()

    # ==============================
    # CARGAR ARCHIVO JSON
    # ==============================
    def cargar_archivo(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, "r") as f:
                datos = json.load(f)

                # Si el JSON es diccionario
                for id_producto, item in datos.items():
                    producto = Producto(
                        item["id"],
                        item["nombre"],
                        item["precio"],
                        item["cantidad"]
                    )
                    self.productos[id_producto] = producto
        else:
            print("⚠ Archivo de inventario no encontrado.")

    # ==============================
    # LISTAR PRODUCTOS
    # ==============================
    def listar_productos(self):
        return self.productos.values()

    # ==============================
    # CALCULAR VALOR TOTAL
    # ==============================
    def calcular_valor_total(self):
        total = 0
        for producto in self.productos.values():
            total += producto.precio * producto.cantidad
        return total