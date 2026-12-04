def validar_producto(datos_producto):

    if not isinstance(datos_producto, dict):

        return "El formato de los datos de producto debe ser valido"

    atributos_texto = ["nombre", "marca", "descripcion", "color"]

    for atributo in atributos_texto:
        if atributo not in datos_producto:
            return f"El campo {atributo} es obligatorio"

        if not isinstance(datos_producto[atributo], str) or not datos_producto[atributo].strip():
            return f"El campo {atributo} debe ser una cadena de texto y no debe estar vacia"

    if "id_producto" not in datos_producto:
        return "El identificador de producto es obligatorio"

    if type(datos_producto["id_producto"]) is not int or datos_producto["id_producto"] <= 0:
        return "El identificador debe ser un numero entero positivo"

    atributos_numericos = ["precio","peso"]   

    for atributo in atributos_numericos:
        if atributo not in datos_producto:
            return f"El campo {atributo} es obligatorio"

        if type(datos_producto[atributo]) not in (int, float):
            return f"El campo {atributo} debe ser numerico"

        if datos_producto[atributo] < 0:
            return f"El campo {atributo} no debe ser negativo"

    return None