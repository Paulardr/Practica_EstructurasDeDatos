from structures.ListaEnlazada import ListaEnlazada

lista_enlazada_pedidos = ListaEnlazada()

def crear_pedido(pedido):
    lista_enlazada_pedidos.insertar(pedido)

def obtener_pedido(id_pedido):
    return lista_enlazada_pedidos.buscar(id_pedido)

def listar_pedidos():
    return lista_enlazada_pedidos.listar()

def eliminar_pedido(id_pedido):
    return lista_enlazada_pedidos.eliminar(id_pedido)

def modificar_pedido(pedido):
    return lista_enlazada_pedidos.actualizar(pedido)