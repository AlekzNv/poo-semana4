# Sistema Básico de Gestión de Restaurante (POO en Python)

**Estudiante:** Duffer Alejandro Ojeda Utreras

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión para un restaurante aplicando los fundamentos de la Programación Orientada a Objetos (POO) en Python. El programa permite modelar los productos del menú y los clientes del establecimiento, así como registrarlos y visualizarlos de forma organizada mediante una clase de servicio.

## Estructura del proyecto
```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
README.md
```

- **`modelos/producto.py`**: Define la clase `Producto` con sus atributos (`codigo`, `nombre`, `categoria`, `precio`), constructor `__init__()`, método para actualizar el precio y el método especial `__str__()`.
- **`modelos/cliente.py`**: Define la clase `Cliente` con sus atributos (`identificacion`, `nombre`, `telefono`), constructor `__init__()`, método para actualizar el teléfono y el método especial `__str__()`.
- **`servicios/restaurante.py`**: Define la clase `Restaurante`, encargada de administrar las listas de productos y clientes registrados, incorporando métodos para agregar y mostrar cada entidad.
- **`main.py`**: Archivo principal de ejecución que importa las clases necesarias, instancia los objetos, los asocia al servicio y muestra los resultados en consola.

## Importancia de modularizar el software y separar responsabilidades
Dividir un proyecto en módulos y separar las responsabilidades facilita el orden, la lectura y el mantenimiento del código a medida que crece. Al aislar las entidades de datos en la carpeta `modelos`, la lógica de gestión en `servicios` y la ejecución en `main.py`, cada archivo cumple una función específica; esto permite corregir errores o ampliar funcionalidades en un módulo sin afectar el funcionamiento del resto del sistema.
