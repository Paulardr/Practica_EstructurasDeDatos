from models.ProductoPedido import ProductoPedido
from serializers.ProductoSerializer import serializar_producto, deserializar_producto

def serializar_producto_pedido(producto_pedido):
    
    return {
        "producto": serializar_producto(producto_pedido.producto),
        "cantidad": producto_pedido.cantidad
    }


def deserializar_producto_pedido(datos):

    return ProductoPedido (deserializar_producto(datos["producto"]), datos["cantidad"])