from models.Producto import Producto

def serializar_producto(producto):
    return{
        "id_producto": producto.id_producto,
        "nombre": producto.nombre,
        "marca": producto.marca,
        "descripcion": producto.descripcion,
        "precio": producto.precio,
        "beneficio": producto.beneficio,
        "color": producto.color
    }

def deserializar_producto(datos):
    return Producto(
        datos["id_producto"],
        datos["nombre"],
        datos["marca"],
        datos["descripcion"],
        datos["precio"],
        datos["beneficio"],
        datos["color"]
    )