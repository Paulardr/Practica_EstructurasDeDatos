from flask import Blueprint, request, jsonify

from services.ProductoService import registrar_producto, consultar_producto, consultar_productos
from validators.ProductoValidator import validar_producto

productos_bp = Blueprint("productos", __name__)

@productos_bp.route("/productos", methods=["POST"])
def crear_producto():

    datos_producto = request.get_json(silent=True)
    error = validar_producto(datos_producto)

    if error is not None:
        return jsonify({"error": error}), 400

    try:
        producto = registrar_producto(datos_producto)

        return jsonify({
            "mensaje": "Producto creado correctamente",
            "producto": producto
        }), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 409


@productos_bp.route("/productos/<int:id_producto>", methods=["GET"])
def buscar_producto(id_producto):

    producto = consultar_producto(id_producto)

    if producto is None:
        return jsonify ({"error": "El producto no se ha encontrado"}), 404

    return jsonify(producto), 200

@productos_bp.route("/productos", methods=["GET"])
def listar_productos():

    productos = consultar_productos()

    return jsonify(productos), 200