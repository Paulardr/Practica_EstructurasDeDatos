# API REST - Gestión de productos y pedidos

## Descripción del proyecto

API REST desarrollada utilizando Python y Flask para la gestión de productos y pedidos mediante estructuras de datos.

El proyecto permite registrar y consultar productos, así como crear, consultar, actualizar y eliminar pedidos. Además, incorpora mecanismos de validación, serialización, gestión de errores y persistencia de datos mediante archivos JSON.

## Tecnologías y herramientas utilizadas

- Python 3.13.7
- Flask
- JSON
- Visual Studio Code
- Postman
- Git y GitHub

## Estructuras de datos

- **Árbol binario de búsqueda:** almacenamiento y búsqueda de productos mediante su identificador.
- **Lista enlazada:** almacenamiento y gestión dinámica de pedidos.
- **Lista de Python:** almacenamiento de los productos asociados a cada pedido y sus cantidades.

## Arquitectura del proyecto

El proyecto sigue una arquitectura por capas, separando las diferentes responsabilidades de la aplicación.

| Directorio | Responsabilidad |
|---|---|
| models | Definición de las entidades. |
| structures | Implementación de las estructuras de datos. |
| serializers | Serialización y deserialización de objetos. |
| repositories | Acceso y gestión de los datos. |
| validators | Validación de los datos recibidos. |
| services | Lógica de negocio. |
| routes | Definición de los endpoints. |
| persistence | Almacenamiento y recuperación de datos. |
| data | Archivos JSON de productos y pedidos. |

El archivo `app.py` actúa como punto de entrada de la aplicación.

## Endpoints de la API

### Productos

| Método HTTP | Endpoint | Descripción |
|---|---|---|
| POST | `/productos` | Registrar un producto. |
| GET | `/productos/{id_producto}` | Consultar un producto. |
| GET | `/productos` | Obtener todos los productos ordenados por identificador. |

### Pedidos

| Método HTTP | Endpoint | Descripción |
|---|---|---|
| POST | `/pedidos` | Registrar un pedido. |
| GET | `/pedidos/{id_pedido}` | Consultar un pedido. |
| GET | `/pedidos` | Obtener todos los pedidos. |
| PUT | `/pedidos/{id_pedido}` | Actualizar un pedido. |
| DELETE | `/pedidos/{id_pedido}` | Eliminar un pedido. |

## Persistencia de datos

La aplicación incorpora un mecanismo de almacenamiento permanente mediante los archivos `productos.json` y `pedidos.json`.

Los productos se almacenan siguiendo un recorrido pre-order, permitiendo conservar la estructura original del árbol binario durante la recuperación de los datos.

Los pedidos almacenan los identificadores y las cantidades de los productos asociados, evitando duplicar información.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/Paulardr/Practica_EstructurasDeDatos.git
```

### 2. Crear un entorno virtual

Desde el directorio raíz del proyecto:

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 5. Ejecutar la aplicación

```bash
python app.py
```

La API estará disponible en:

http://127.0.0.1:5000

## Pruebas

Las pruebas de los endpoints se han realizado mediante Postman, comprobando tanto las operaciones correctas como las validaciones, la gestión de errores y los códigos de estado HTTP correspondientes.


