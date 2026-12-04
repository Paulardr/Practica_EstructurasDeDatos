from repositories.ProductoRepository import crear_producto, obtener_producto, obtener_productos
from serializers.ProductoSerializer import deserializar_producto, serializar_producto

def registrar_producto(datos_producto):

    producto = deserializar_producto(datos_producto)
    crear_producto(producto)
    return serializar_producto(producto)

def consultar_producto(id_producto):

    producto = obtener_producto(id_producto)
    if producto is None:
        return None

    return serializar_producto(producto)

def consultar_productos():

    productos = obtener_productos()

    return [
        serializar_producto(producto)
        for producto in productos
    ]