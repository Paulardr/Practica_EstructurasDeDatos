from structures.NodoPedido import NodoPedido

class ListaEnlazada:
    def __init__(self):
        self.head = None

    def buscar(self, id_pedido):
        actual = self.head

        while actual is not None:
            if actual.pedido.id_pedido == id_pedido:
                return actual.pedido
            actual = actual.next

        return None

    def insertar(self, pedido):
        if self.buscar(pedido.id_pedido) is not None:
            raise ValueError ("Ya existe un pedido con ese ID")

        nuevoNodo = NodoPedido(pedido)

        if self.head is None:
            self.head = nuevoNodo
            return

        actual = self.head

        while actual.next is not None:
            actual = actual.next

        actual.next = nuevoNodo

    def listar(self):

        pedidos = []
        actual = self.head

        while actual is not None:
            pedidos.append(actual.pedido)
            actual = actual.next

        return pedidos

    def actualizar(self, pedido):

        actual = self.head

        while actual is not None:

            if actual.pedido.id_pedido == pedido.id_pedido:
                actual.pedido = pedido
                return True

            actual = actual.next
        
        return False

    def eliminar(self, id_pedido):

        actual = self.head
        anterior = None

        while actual is not None:
            if actual.pedido.id_pedido == id_pedido:

                if anterior is None:
                    self.head = actual.next

                else:
                    anterior.next = actual.next

                return True

            anterior = actual
            actual = actual.next

        return False