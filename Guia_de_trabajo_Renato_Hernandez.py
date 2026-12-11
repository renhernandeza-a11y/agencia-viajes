import os
os.system("cls")

def leer_opcion():
    """Lee y valida una opción del menú principal."""
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def cupos_tipo(tipo, paquetes, oferta):
    """Muestra el total de cupos de los paquetes de un tipo."""
    total = 0
    tipo = tipo.strip().lower()

    for codigo in paquetes:
        if paquetes[codigo][1].lower() == tipo:
            total += oferta[codigo][1]

    print("El total de cupos disponibles es:", total)


def busqueda_precio(p_min, p_max, paquetes, oferta):
    """Busca paquetes dentro de un rango de precios que tengan cupos."""
    encontrados = []

    for codigo in oferta:
        precio = oferta[codigo][0]
        cupos = oferta[codigo][1]

        if p_min <= precio <= p_max and cupos != 0:
            nombre = paquetes[codigo][0]
            encontrados.append(nombre + "--" + codigo)

    encontrados.sort(key=lambda elemento: elemento("--")[0].lower())

    if len(encontrados) == 0:
        print("No hay paquetes en ese rango de precios.")
    else:
        print("Los paquetes encontrados son:", encontrados)


def buscar_codigo(codigo, paquetes, oferta):
    """Retorna True si el código está registrado en los diccionarios."""
    codigo = codigo.strip().upper()

    for clave in paquetes:
        if clave.upper() == codigo:
            return True

    for clave in oferta:
        if clave.upper() == codigo:
            return True

    return False


def actualizar_precio(codigo, nuevo_precio, paquetes, oferta):
    """Actualiza el precio de un paquete si existe."""
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, paquetes, oferta):
        
        for clave in oferta:
            if clave.upper() == codigo:
                oferta[clave][0] = nuevo_precio
                return True

    return False




def validar_codigo(codigo, paquetes, oferta):
    return codigo.strip() != "" and not buscar_codigo(codigo, paquetes, oferta)


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    return tipo.strip().lower() in ["aventura", "relax", "cultural"]


def validar_duracion(duracion):
    return type(duracion) == int and duracion > 0


def validar_si_no(respuesta):
    return respuesta.strip().lower() in ["s", "n"]


def validar_ciudad(ciudad):
    return ciudad.strip() != ""


def validar_precio(precio):
    return type(precio) == int and precio > 0


def validar_cupos(cupos):
    return type(cupos) == int and cupos >= 0


def agregar_paquete(codigo, nombre, tipo, duracion_dias, incluye_vuelo,
                    incluye_guia, ciudad_base, precio, cupos, paquetes, oferta):
    """Agrega el paquete en los dos diccionarios."""
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, paquetes, oferta):
        return False

    paquetes[codigo] = [
        nombre.strip(),
        tipo.strip().lower(),
        duracion_dias,
        incluye_vuelo,
        incluye_guia,
        ciudad_base.strip()
    ]
    oferta[codigo] = [precio, cupos]
    return True


def eliminar_paquete(codigo, paquetes, oferta):
    """Elimina un paquete de ambos diccionarios si existe."""
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, paquetes, oferta):
        for clave in list(paquetes.keys()):
            if clave.upper() == codigo:
                del paquetes[clave]
                break

        for clave in list(oferta.keys()):
            if clave.upper() == codigo:
                del oferta[clave]
                break

        return True

    return False


def leer_entero(mensaje):
    """Solicita un entero. Se usa para los datos que necesitan conversión."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar valores enteros")


def main():

    paquetes = {
        "TW001": ["Caribe Express", "relax", 7, True, False, "Santiago"],
        "TW002": ["Aventura Patagonia", "aventura", 10, False, True, "Puerto Montt"],
        "TW003": ["Europa Cultural", "cultural", 15, True, True, "Santiago"],
        "TW004": ["Altiplano Trek", "aventura", 8, False, True, "Arica"],
        "TW005": ["Playa Relax", "relax", 5, True, False, "La Serena"],
        "TW006": ["Santiago Histórico", "cultural", 3, False, True, "Santiago"]
    }

    oferta = {
        "TW001": [850000, 20],
        "TW002": [620000, 12],
        "TW003": [2990000, 0],
        "TW004": [480000, 8],
        "TW005": [390000, 15],
        "TW006": [180000, 25]
    }

    opcion = 0

    while opcion != 6:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de paquete")
        print("2. Búsqueda de paquetes por rango de precio")
        print("3. Actualizar precio de paquete")
        print("4. Agregar paquete")
        print("5. Eliminar paquete")
        print("6. Salir")
        print("====================================")

        opcion = leer_opcion()

        if opcion == 1:
            tipo = input("Ingrese tipo de paquete a consultar: ")
            cupos_tipo(tipo, paquetes, oferta)

        elif opcion == 2:

            rango_valido = False
            while not rango_valido:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))

                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("Los precios deben ser mayores o iguales a cero y el mínimo no puede superar al máximo.")
                    else:
                        rango_valido = True
                except ValueError:
                    print("Debe ingresar valores enteros")

            busqueda_precio(p_min, p_max, paquetes, oferta)

        elif opcion == 3:
            repetir = "s"

            while repetir == "s":
                codigo = input("Ingrese código del paquete: ").strip()
                nuevo_precio = leer_entero("Ingrese nuevo precio: ")

                while not validar_precio(nuevo_precio):
                    print("El precio debe ser un número entero mayor que cero")
                    nuevo_precio = leer_entero("Ingrese nuevo precio: ")

                resultado = actualizar_precio(
                    codigo, nuevo_precio, paquetes, oferta
                )

                if resultado:
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                while not validar_si_no(repetir):
                    print("Debe ingresar s o n")
                    repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcion == 4:
            print("\nIngrese los datos del nuevo paquete:")

            codigo = input("Ingrese código del paquete: ")
            nombre = input("Ingrese nombre del paquete: ")
            tipo = input("Ingrese tipo (aventura/relax/cultural): ")
            duracion_texto = input("Ingrese duración (días): ")
            vuelo = input("¿Incluye vuelo? (s/n): ")
            guia = input("¿Incluye guía turístico? (s/n): ")
            ciudad = input("Ingrese ciudad base: ")
            precio_texto = input("Ingrese precio: ")
            cupos_texto = input("Ingrese cupos: ")


            try:
                duracion = int(duracion_texto)
                precio = int(precio_texto)
                cupos = int(cupos_texto)
                numeros_validos = True
            except ValueError:
                numeros_validos = False
                duracion = 0
                precio = 0
                cupos = -1

            datos_validos = True

            if not validar_codigo(codigo, paquetes, oferta):
                print("El código no es válido o ya existe")
                datos_validos = False

            if not validar_nombre(nombre):
                print("El nombre no puede estar vacío")
                datos_validos = False

            if not validar_tipo(tipo):
                print("El tipo debe ser aventura, relax o cultural")
                datos_validos = False

            if not numeros_validos:
                print("La duración, el precio y los cupos deben ser números enteros")
                datos_validos = False
            else:
                if not validar_duracion(duracion):
                    print("La duración debe ser un entero mayor que cero")
                    datos_validos = False
                if not validar_precio(precio):
                    print("El precio debe ser un entero mayor que cero")
                    datos_validos = False
                if not validar_cupos(cupos):
                    print("Los cupos deben ser un entero mayor o igual a cero")
                    datos_validos = False

            if not validar_si_no(vuelo):
                print("La respuesta de incluye vuelo debe ser s o n")
                datos_validos = False

            if not validar_si_no(guia):
                print("La respuesta de incluye guía debe ser s o n")
                datos_validos = False

            if not validar_ciudad(ciudad):
                print("La ciudad base no puede estar vacía")
                datos_validos = False

            if datos_validos:
                incluye_vuelo = vuelo.strip().lower() == "s"
                incluye_guia = guia.strip().lower() == "s"

                resultado = agregar_paquete(
                    codigo, nombre, tipo, duracion, incluye_vuelo,
                    incluye_guia, ciudad, precio, cupos, paquetes, oferta
                )

                if resultado:
                    print("Paquete agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código del paquete a eliminar: ")
            resultado = eliminar_paquete(codigo, paquetes, oferta)

            if resultado:
                print("Paquete eliminado")
            else:
                print("El código no existe")

    print("Programa finalizado.")



if __name__ == "__main__":
    main()
