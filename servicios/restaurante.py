# Importamos los modelos desde su carpeta
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    # Creamos el restaurante con sus listas vacías para productos y clientes
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    # Recorre e imprime todos los productos guardados
    def mostrar_productos(self):
        print(f"\n--- Menú de Productos ({self.nombre}) ---")
        if not self.productos:
            print("No hay productos registrados.")
        else:
            for producto in self.productos:
                print(f"- {producto}")

    # Recorre e imprime la lista de clientes
    def mostrar_clientes(self):
        print(f"\n--- Clientes Registrados ({self.nombre}) ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        else:
            for cliente in self.clientes:
                print(f"- {cliente}")