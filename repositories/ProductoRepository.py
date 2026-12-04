from structures.ArbolBinario import ArbolBinario

arbol_productos = ArbolBinario()

def crear_producto(producto):
    arbol_productos.insertar(producto)

def obtener_producto(id_producto):
    return arbol_productos.buscar(id_producto)

def obtener_productos():
    return arbol_productos.obtener_productos()