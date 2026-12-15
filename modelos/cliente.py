class Cliente:
    # Constructor con la información del cliente
    def __init__(self, identificacion: str, nombre: str, telefono: str):
        self.identificacion = identificacion
        self.nombre = nombre
        self.telefono = telefono

    # Actualiza el número de contacto
    def actualizar_telefono(self, nuevo_telefono: str):
        self.telefono = nuevo_telefono

    # Formato de texto legible para imprimir los datos del cliente
    def __str__(self) -> str:
        return f"ID: {self.identificacion} | Nombre: {self.nombre} | Teléfono: {self.telefono}"