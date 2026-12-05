from repositories.PedidoRepository import crear_pedido, obtener_pedido, listar_pedidos, eliminar_pedido, modificar_pedido
from repositories.ProductoRepository import obtener_producto
from serializers.PedidoSerializer import serializar_pedido, deserializar_pedido
from serializers.ProductoPedidoSerializer import deserializar_producto_pedido

def preparar_productos_pedido(datos_pedido):

    productos_pedido = []

    for datos_producto in datos_pedido["productos_pedido"]:
        producto = obtener_producto(datos_producto["id_producto"])

        if producto is None:
            raise LookupError ( f"No existe el producto con identificador {datos_producto["id_producto"]}")

        productos_pedido = deserializar_producto_pedido(datos_producto, producto)
        productos_pedido.append(productos_pedido)

    return productos_pedido

def registrar_pedido(datos_pedido):

    productos_pedido = preparar_productos_pedido(datos_pedido)
    pedido = deserializar_pedido(datos_pedido, productos_pedido)
    crear_pedido(pedido)

    return serializar_pedido(pedido)

def consultar_pedido(id_pedido):

    pedido = obtener_pedido(id_pedido)
    if pedido is None:
        return None

    return serializar_pedido(pedido)

def consultar_pedidos():

    pedidos = listar_pedidos()

    return [serializar_pedido(pedido) for pedido in pedidos]

def actualizar_pedido(id_pedido, datos_pedido):

    if obtener_pedido(id_pedido) is None:
        return None

    productos_pedido = preparar_productos_pedido(datos_pedido)
    pedido = deserializar_pedido(datos_pedido, productos_pedido)

    if not modificar_pedido(pedido):
        return None

    return serializar_pedido(pedido)

def borrar_pedido(id_pedido):

    return eliminar_pedido(id_pedido)

