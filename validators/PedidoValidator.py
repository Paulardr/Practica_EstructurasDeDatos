from datetime import date

def validar_pedido(datos_pedido):
    if not isinstance(datos_pedido, dict):
        return "El json recibido no es valido"

    if "id_pedido" not in datos_pedido:
        return "El identificador es obligatorio"

    if type(datos_pedido["id_pedido"]) is not int:
        return "El identificador debe ser un numero entero"

    if datos_pedido["id_pedido"] <= 0:
        return "El identificador debe ser mayor que 0"

    atributos = ["nombre_usuario", "fecha"]

    for atributo in atributos:

        if atributo not in datos_pedido:
            return f"El campo {atributo} es obligatorio"

        if not isinstance(datos_pedido[atributo], str):
            return f"El campo {atributo} debe ser una cadena de texto"

        if not datos_pedido[atributo].strip():
            return f"El campo {atributo} no puede estar vacio"

    try:
        fecha = date.fromisoformat(datos_pedido["fecha"])

        if fecha.isoformat() != datos_pedido["fecha"]:
            return "La fecha debe tener el formato YYYY-MM-DD"

    except ValueError:
        return "La fecha debe ser valida y tener el formato YYYY-MM-DD"

    if "productos_pedido" not in datos_pedido:
        return "El campo productos_pedido es obligatorio"

    if not isinstance(datos_pedido["productos_pedido"], list):
        return "El campo productos_pedido debe ser una lista"

    if not datos_pedido["productos_pedido"]:
        return "El pedido debe contener al menos un producto"

    for producto in datos_pedido["productos_pedido"]:

        if not isinstance(producto, dict):
            return "Los productos del pedido deben ser json"

        atributos = ["id_producto", "cantidad"]

        for atributo in atributos:

            if atributo not in producto:
                return f"El campo {atributo} es obligatorio"

            if type(producto[atributo]) is not int:
                return f"El campo {atributo} debe ser un numero entero"

            if producto[atributo] <= 0:
                return f"El campo {atributo} debe ser mayor que 0"

    return None