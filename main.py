# Traemos las clases de modelos y servicios
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Instanciamos el restaurante
    mi_restaurante = Restaurante("Sabores del Oriente")

    # Creamos algunos productos de prueba y los agregamos
    producto1 = Producto("P01", "Encebollado Mixto", "Plato Fuerte", 4.50)
    producto2 = Producto("P02", "Ceviche de Camarón", "Entrada", 6.00)
    producto3 = Producto("P03", "Jugo Natural de Naranja", "Bebida", 1.75)

    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3)

    # Registramos un par de clientes
    cliente1 = Cliente("0912345678", "Carlos Mendoza", "0991122334")
    cliente2 = Cliente("0987654321", "María Fernanda Ruiz", "0984455667")

    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    # Probamos los métodos de actualización
    producto1.actualizar_precio(5.00)
    cliente2.actualizar_telefono("0979988776")

    # Mostramos todo en consola
    print(f"=== SISTEMA DE GESTIÓN: {mi_restaurante.nombre.upper()} ===")
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


# Ejecuta el programa principal
if __name__ == "__main__":
    main()