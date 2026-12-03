from models.Pedido import Pedido
from serializers.ProductoPedidoSerializer import serializar_producto_pedido, deserializar_producto_pedido

def serializar_pedido(pedido):
    return {
        "id_pedido": pedido.id_pedido,
        "nombre_usuario": pedido.nombre_usuario,
        "fecha": pedido.fecha,
        "productos_pedido": [
            serializar_producto_pedido(producto_pedido)
            for producto_pedido in pedido.productos_pedido
        ]
    }


def deserializar_pedido(datos):
    pedido = Pedido(
        datos["id_pedido"],
        datos["nombre_usuario"],
        datos["fecha"]
    )

    pedido.productos_pedido = [
        deserializar_producto_pedido(producto_pedido)
        for producto_pedido in datos["productos_pedido"]
    ]

    return pedido