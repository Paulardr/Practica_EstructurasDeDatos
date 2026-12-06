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

    def obtener_productos(self):
        resultado = []
        self.in_order(self.root, resultado)
        return resultado

    def in_order(self, nodo, resultado):
        if nodo is not None:
            self.in_order(nodo.left, resultado)
            resultado.append(nodo.producto)
            self.in_order(nodo.right, resultado)

    def obtener_productos_preorder(self):
        resultado = []
        self.pre_order(self.root, resultado)
        return resultado

    def pre_order(self, nodo, resultado):
        if nodo is not None:
            resultado.append(nodo.producto)
            self.pre_order(nodo.left, resultado)
            self.pre_order(nodo.right, resultado)