from flask import Blueprint, request, jsonify
from services.PedidoService import registrar_pedido, consultar_pedido, consultar_pedidos, actualizar_pedido, borrar_pedido
from validators.PedidoValidator import validar_pedido

pedidos_bp = Blueprint("pedidos",__name__)

@pedidos_bp.route("/pedidos", methods=["POST"])
def crear_pedido():

    datos_pedido = request.get_json(silent=True)

    error = validar_pedido(datos_pedido)

    if error is not None:
        return jsonify({"error": error}), 400

    try:

        pedido = registrar_pedido(datos_pedido)

        return jsonify({
            "mensaje": "Pedido creado correctamente",
            "pedido": pedido
        }), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 409

    except LookupError as error:
        return jsonify({"error": str(error)}), 404

@pedidos_bp.route("/pedidos/<int:id_pedido>", methods=["GET"])
def buscar_pedido(id_pedido):
    
    pedido = consultar_pedido(id_pedido)

    if pedido is None:
        return jsonify({"error": "No se ha encontrado un pedido con ese identificador"}), 404

    return jsonify(pedido), 200

@pedidos_bp.route("/pedidos", methods=["GET"])
def listar_pedidos():

    pedidos = consultar_pedidos()

    return jsonify(pedidos), 200


@pedidos_bp.route("/pedidos/<int:id_pedido>", methods=["PUT"])
def modificar_pedido(id_pedido):

    datos_pedido = request.get_json(silent=True)

    error = validar_pedido(datos_pedido)

    if error is not None:
        return jsonify({"error": error}), 400

    if datos_pedido["id_pedido"] != id_pedido:
        return jsonify({
            "error": "El identificador introducido no equivale al establecido en la url"
        }), 400

    try:

        pedido = actualizar_pedido(id_pedido, datos_pedido)

        if pedido is None:
            return jsonify({
                "error": "No se ha encontrado un pedido con ese identificador"
            }), 404

        return jsonify({
            "mensaje": "Pedido actualizado correctamente",
            "pedido": pedido
        }), 200

    except LookupError as error:
        return jsonify({"error": str(error)}), 404

@pedidos_bp.route("/pedidos/<int:id_pedido>", methods=["DELETE"])
def eliminar_pedido(id_pedido):

    eliminado = borrar_pedido(id_pedido)

    if not eliminado:
        return jsonify({
            "error": "No se ha encontrado un pedido con ese identificador"
        }), 404

    return jsonify({
        "mensaje": "Pedido eliminado correctamente"
    }), 200