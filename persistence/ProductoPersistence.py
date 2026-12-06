import json
from pathlib import Path
from serializers.ProductoSerializer import serializar_producto, deserializar_producto

RUTA_PRODUCTOS = (Path(__file__).resolve().parent.parent / "data" / "productos.json")

def guardar_productos(productos):
    datos = [
        serializar_producto(producto)
        for producto in productos
    ]

    with open(RUTA_PRODUCTOS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def cargar_productos():
    if not RUTA_PRODUCTOS.exists():
        return []

    with open(RUTA_PRODUCTOS, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return [
        deserializar_producto(producto)
        for producto in datos
    ]