def leer_opcion():
    """Solicita una opcion hasta que sea un entero entre 1 y 6."""
    opcionMenu = 0

    while opcionMenu < 1 or opcionMenu > 6:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("====================================")
        try:
            opcionMenu = int(input("Ingrese opción: "))
            if opcionMenu < 1 or opcionMenu > 6:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
            opcionMenu = 0

    return opcionMenu


def unidades_categoria(herramientas, bodega, categoria):
    totalUnidades = 0
    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
            totalUnidades += bodega[codigo][1]
    print("El total de unidades disponibles es:", totalUnidades)


def busqueda_precio(herramientas, bodega, pMin, pMax):
    herramientasEncontradas = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if pMin <= precio <= pMax and unidades > 0:
            nombre = herramientas[codigo][0]
            herramientasEncontradas.append(nombre + "--" + codigo)

    herramientasEncontradas.sort(key=str.lower)
    if len(herramientasEncontradas) > 0:
        print("Las herramientas encontradas son:", herramientasEncontradas)
    else:
        print("No hay herramientas en ese rango de precios.")


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def actualizar_precio(bodega, codigo, nuevoPrecio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevoPrecio
        return True
    return False


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria,
                        subcategoria, marca, paisOrigen, esElectrica,
                        precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False

    herramientas[codigo] = [nombre, categoria, subcategoria, marca,
                            paisOrigen, esElectrica == "s"]
    bodega[codigo] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_subcategoria(subcategoria):
    return subcategoria.strip() != ""


def validar_marca(marca):
    return marca.strip() != ""


def validar_pais_origen(paisOrigen):
    return paisOrigen.strip() != ""


def validar_es_electrica(esElectrica):
    return esElectrica in ("s", "n")


def validar_precio(precio):
    return isinstance(precio, int) and precio > 0


def validar_unidades(unidades):
    return isinstance(unidades, int) and unidades >= 0


def main():
    herramientas = {
        "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
        "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
        "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
        "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
        "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True]
    }
    bodega = {
        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4]
    }

    opcionMenu = 0
    while opcionMenu != 6:
        opcionMenu = leer_opcion()

        if opcionMenu == 1:
            categoria = input("Ingrese categoría a consultar: ").strip()
            unidades_categoria(herramientas, bodega, categoria)

        elif opcionMenu == 2:
            rangoValido = False
            while not rangoValido:
                try:
                    precioMinimo = int(input("Ingrese precio mínimo: "))
                    precioMaximo = int(input("Ingrese precio máximo: "))
                    if 0 <= precioMinimo <= precioMaximo:
                        rangoValido = True
                    else:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)

        elif opcionMenu == 3:
            respuesta = "s"
            while respuesta == "s":
                codigo = input("Ingrese código de la herramienta: ").strip().upper()
                precioValido = False
                while not precioValido:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                        if validar_precio(nuevoPrecio):
                            precioValido = True
                        else:
                            print("El nuevo precio debe ser mayor que cero")
                    except ValueError:
                        print("Debe ingresar un valor entero")

                actualizado = actualizar_precio(bodega, codigo, nuevoPrecio)
                if actualizado:
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                while respuesta != "s" and respuesta != "n":
                    print("Debe ingresar s o n")
                    respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcionMenu == 4:
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            nombre = input("Ingrese nombre: ").strip()
            categoria = input("Ingrese categoría: ").strip()
            subcategoria = input("Ingrese subcategoría: ").strip()
            marca = input("Ingrese marca: ").strip()
            paisOrigen = input("Ingrese país de origen: ").strip()
            esElectrica = input("¿Es eléctrica? (s/n): ").strip().lower()
            textoPrecio = input("Ingrese precio: ")
            textoUnidades = input("Ingrese unidades: ")

            datosValidos = True

            if not validar_codigo(codigo):
                print("El código no puede estar vacío")
                datosValidos = False
            if not validar_nombre(nombre):
                print("El nombre no puede estar vacío")
                datosValidos = False
            if not validar_categoria(categoria):
                print("La categoría no puede estar vacía")
                datosValidos = False
            if not validar_subcategoria(subcategoria):
                print("La subcategoría no puede estar vacía")
                datosValidos = False
            if not validar_marca(marca):
                print("La marca no puede estar vacía")
                datosValidos = False
            if not validar_pais_origen(paisOrigen):
                print("El país de origen no puede estar vacío")
                datosValidos = False
            if not validar_es_electrica(esElectrica):
                print("Debe indicar s o n para eléctrica")
                datosValidos = False

            try:
                precio = int(textoPrecio)
                unidades = int(textoUnidades)
            except ValueError:
                print("El precio y las unidades deben ser valores enteros")
                datosValidos = False
            else:
                if not validar_precio(precio):
                    print("El precio debe ser mayor que cero")
                    datosValidos = False
                if not validar_unidades(unidades):
                    print("Las unidades deben ser mayores o iguales a cero")
                    datosValidos = False

            if datosValidos:
                agregado = agregar_herramienta(
                    herramientas, bodega, codigo, nombre, categoria,
                    subcategoria, marca, paisOrigen, esElectrica, precio, unidades
                )
                if agregado:
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")

        elif opcionMenu == 5:
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            eliminado = eliminar_herramienta(herramientas, bodega, codigo)
            if eliminado:
                print("Herramienta eliminada")
            else:
                print("El código no existe")
                
    print("Programa finalizado.")


if __name__ == "__main__":
    main()