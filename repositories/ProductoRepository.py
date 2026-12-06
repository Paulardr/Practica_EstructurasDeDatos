from structures.ArbolBinario import ArbolBinario
from persistence.ProductoPersistence import guardar_productos, cargar_productos

arbol_productos = ArbolBinario()

def crear_producto(producto):
    arbol_productos.insertar(producto)
    guardar_productos(arbol_productos.obtener_productos_preorder())

def obtener_producto(id_producto):
    return arbol_productos.buscar(id_producto)

def obtener_productos():
    return arbol_productos.obtener_productos()

def inicializar_productos():
    productos = cargar_productos()
    for producto in productos:
        arbol_productos.insertar(producto)