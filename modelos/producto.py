class Producto:
    # Inicializamos los datos básicos de cada plato o bebida
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Permite cambiar el precio siempre que sea mayor a cero
    def actualizar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.precio = nuevo_precio

    # Define cómo se muestra el producto al hacer print()
    def __str__(self) -> str:
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"