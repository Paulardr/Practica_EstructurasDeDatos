import json
from pathlib import Path

RUTA_PEDIDOS = (Path(__file__).resolve().parent.parent / "data" / "pedidos.json")

def guardar_pedidos(pedidos):
    datos = []
    for pedido in pedidos:
        datos_pedido = {
            "id_pedido": pedido.id_pedido,
            "nombre_usuario": pedido.nombre_usuario,
            "fecha": pedido.fecha,
            "productos_pedido": [
                {
                    "id_producto": producto_pedido.producto.id_producto,
                    "cantidad": producto_pedido.cantidad
                }
                for producto_pedido in pedido.productos_pedido
            ]
        }

        datos.append(datos_pedido)

    with open(RUTA_PEDIDOS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def cargar_pedidos():
    if not RUTA_PEDIDOS.exists():
        return []

    with open(RUTA_PEDIDOS, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos