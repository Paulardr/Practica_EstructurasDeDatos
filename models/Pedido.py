class Pedido:
    def __init__ (self, id_pedido, nombre_usuario, fecha):
        self.id_pedido = id_pedido
        self.nombre_usuario = nombre_usuario
        self.fecha = fecha
        self.productos_pedido = []