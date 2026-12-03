from structures.NodoProducto import NodoProducto

class ArbolBinario:
    def __init__(self):
        self.root = None

    def insertar(self, producto):
        self.root = self.insertarFunc(self.root, producto)

    def insertarFunc(self, root, producto):
        if root is None:
            return NodoProducto(producto)

        if producto.id_producto < root.producto.id_producto:
            root.left = self.insertarFunc(root.left, producto)

        elif producto.id_producto > root.producto.id_producto:
            root.right = self.insertarFunc(root.right, producto)

        else:
            raise ValueError("Ya existe un producto con ese ID")

        return root

    def buscar(self, id_producto):
        return self.buscarFunc(self.root, id_producto)

    def buscarFunc(self, root, id_producto):
        if root is None:
            return None

        if id_producto == root.producto.id_producto:
            return root.producto

        if id_producto < root.producto.id_producto:
            return self.buscarFunc(root.left, id_producto)

        return self.buscarFunc(root.right, id_producto)