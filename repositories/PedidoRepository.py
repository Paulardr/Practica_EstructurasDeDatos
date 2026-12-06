from structures.ListaEnlazada import ListaEnlazada
from persistence.PedidoPersistence import guardar_pedidos, cargar_pedidos
from repositories.ProductoRepository import obtener_producto
from serializers.PedidoSerializer import deserializar_pedido
from serializers.ProductoPedidoSerializer import deserializar_producto_pedido

lista_enlazada_pedidos = ListaEnlazada()

def crear_pedido(pedido):
    lista_enlazada_pedidos.insertar(pedido)
    guardar_pedidos(lista_enlazada_pedidos.listar())

def obtener_pedido(id_pedido):
    return lista_enlazada_pedidos.buscar(id_pedido)

def listar_pedidos():
    return lista_enlazada_pedidos.listar()

def eliminar_pedido(id_pedido):
    eliminado = lista_enlazada_pedidos.eliminar(id_pedido)
    if eliminado:
        guardar_pedidos(lista_enlazada_pedidos.listar())

    return eliminado


def modificar_pedido(pedido):
    modificado = lista_enlazada_pedidos.actualizar(pedido)
    if modificado:
        guardar_pedidos(lista_enlazada_pedidos.listar())

    return modificado

def inicializar_pedidos():
    datos_pedidos = cargar_pedidos()

    for datos_pedido in datos_pedidos:
        productos_pedido = []

        for datos_producto in datos_pedido["productos_pedido"]:
            producto = obtener_producto(datos_producto["id_producto"])

            if producto is None:
                raise LookupError(f"No existe el producto con identificador {datos_producto['id_producto']}")

            producto_pedido = deserializar_producto_pedido(datos_producto, producto)
            productos_pedido.append(producto_pedido)

        pedido = deserializar_pedido(datos_pedido, productos_pedido)

        lista_enlazada_pedidos.insertar(pedido)
