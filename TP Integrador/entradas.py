"""
Módulo: entradas.py
Descripción: Manejo de entradas del usuario, lecturas con input() 
             y validaciones de datos carácter por carácter.
"""

def es_digito(caracter: str) -> bool:
    """Verifica si un carácter individual es un dígito del '0' al '9'."""
    return "0" <= caracter <= "9"


def es_letra_minuscula(caracter: str) -> bool:
    """Verifica si un carácter es una letra minúscula (incluye 'ñ')."""
    return ("a" <= caracter <= "z") or caracter == "ñ"


def es_letra_mayuscula(caracter: str) -> bool:
    """Verifica si un carácter es una letra mayúscula (incluye 'Ñ')."""
    return ("A" <= caracter <= "Z") or caracter == "Ñ"


def es_letra(caracter: str) -> bool:
    """Verifica si un carácter es cualquier letra (mayúscula o minúscula)."""
    return es_letra_minuscula(caracter) or es_letra_mayuscula(caracter)


def es_caracter_especial_clave(caracter: str) -> bool:
    """Verifica si un carácter pertenece al conjunto permitido para claves."""
    especiales = "!@#$%^&*()_+-="
    es_especial = False
    for char in especiales:
        if caracter == char:
            es_especial = True
    return es_especial


def es_caracter_permitido_alias(caracter: str) -> bool:
    """Verifica si un carácter es válido para alias (letra, '.', '-', '_')."""
    return es_letra(caracter) or caracter == "." or caracter == "-" or caracter == "_"


def es_cadena_numerica(cadena: str) -> bool:
    """Verifica que todos los caracteres de la cadena sean dígitos."""
    es_valido = True
    if len(cadena) == 0:
        es_valido = False
    else:
        for char in cadena:
            if not es_digito(char):
                es_valido = False
    return es_valido


def es_cadena_solo_letras_y_espacios(cadena: str) -> bool:
    """Verifica que la cadena contenga únicamente letras o espacios."""
    es_valido = True
    if len(cadena) == 0:
        es_valido = False
    else:
        for char in cadena:
            if not es_letra(char) and char != " ":
                es_valido = False
    return es_valido


def pedir_nombre_usuario() -> str:
    """Pide y valida un nombre de usuario de al menos 6 caracteres."""
    usuario = input("Ingrese nombre de usuario (mínimo 6 caracteres): ")
    while len(usuario) < 6:
        print("ERROR: El nombre de usuario debe tener al menos 6 caracteres.")
        usuario = input("Ingrese nombre de usuario: ")
    return usuario


def pedir_clave() -> str:
    """
    Pide y valida una clave:
    - Entre 6 y 18 caracteres.
    - Al menos una mayúscula.
    - Al menos un carácter especial (!@#$%^&*()_+-=).
    """
    clave = input("Ingrese clave: ")
    es_valida = False

    while not es_valida:
        largo = len(clave)
        tiene_mayuscula = False
        tiene_especial = False

        for char in clave:
            if es_letra_mayuscula(char):
                tiene_mayuscula = True
            if es_caracter_especial_clave(char):
                tiene_especial = True

        if 6 <= largo <= 18 and tiene_mayuscula and tiene_especial:
            es_valida = True
        else:
            print("ERROR: La clave debe tener entre 6 y 18 caracteres, "
                  "al menos 1 mayúscula y 1 carácter especial (!@#$%^&*()_+-=).")
            clave = input("Ingrese clave nuevamente: ")

    return clave


def pedir_saldo() -> float:
    """Pide un saldo flotante no negativo y valida que sea numérico."""
    entrada = input("Ingrese saldo inicial: ")
    es_valido = False

    while not es_valido:
        puntos = 0
        solo_numeros = True

        for char in entrada:
            if char == ".":
                puntos += 1
            elif not es_digito(char):
                solo_numeros = False

        if solo_numeros and puntos <= 1 and len(entrada) > 0:
            monto = float(entrada)
            if monto >= 0:
                es_valido = True
            else:
                print("ERROR: El saldo no puede ser negativo.")
                entrada = input("Ingrese saldo inicial nuevamente: ")
        else:
            print("ERROR: Ingrese un valor numérico válido.")
            entrada = input("Ingrese saldo inicial nuevamente: ")

    return float(entrada)


def pedir_cbu() -> str:
    """Pide y valida CBU: exactamente 22 dígitos numéricos y empieza con '0'."""
    cbu = input("Ingrese CBU (22 dígitos, debe empezar con 0): ")
    es_valido = False

    while not es_valido:
        if len(cbu) == 22 and es_cadena_numerica(cbu) and cbu[0] == "0":
            es_valido = True
        else:
            print("ERROR: El CBU debe tener exactamente 22 números y empezar con '0'.")
            cbu = input("Ingrese CBU nuevamente: ")

    return cbu


def pedir_alias() -> str:
    """
    Pide y valida alias:
    - Entre 6 y 16 caracteres.
    - Solo letras, puntos, guiones y guion bajo.
    """
    alias = input("Ingrese alias (6 a 16 caracteres, letras, '.', '-' o '_'): ")
    es_valido = False

    while not es_valido:
        largo = len(alias)
        caracteres_correctos = True

        for char in alias:
            if not es_caracter_permitido_alias(char):
                caracteres_correctos = False

        if 6 <= largo <= 16 and caracteres_correctos:
            es_valido = True
        else:
            print("ERROR: Alias inválido. Debe tener entre 6 y 16 caracteres "
                  "y solo contener letras, '.', '-' o '_'.")
            alias = input("Ingrese alias nuevamente: ")

    return alias


def pedir_texto_solo_letras(mensaje: str, min_len: int, max_len: int) -> str:
    """Pide un texto (nombre o apellido) compuesto solo por letras y espacios."""
    texto = input(mensaje)
    es_valido = False

    while not es_valido:
        largo = len(texto)
        solo_letras = es_cadena_solo_letras_y_espacios(texto)

        if min_len <= largo <= max_len and solo_letras:
            es_valido = True
        else:
            print(f"ERROR: Debe contener solo letras y espacios, "
                  f"y tener entre {min_len} y {max_len} caracteres.")
            texto = input(mensaje)

    return texto


def pedir_dni() -> int:
    """Pide y valida un DNI numérico de entre 7 y 8 cifras."""
    entrada = input("Ingrese DNI (7 u 8 cifras): ")
    es_valido = False

    while not es_valido:
        largo = len(entrada)
        if es_cadena_numerica(entrada) and (largo == 7 or largo == 8):
            es_valido = True
        else:
            print("ERROR: El DNI debe ser numérico y tener entre 7 y 8 cifras.")
            entrada = input("Ingrese DNI nuevamente: ")

    return int(entrada)


def pedir_edad() -> int:
    """Pide y valida una edad numérica entre 18 y 120 años."""
    entrada = input("Ingrese edad (18 a 120 años): ")
    es_valido = False

    while not es_valido:
        if es_cadena_numerica(entrada):
            edad = int(entrada)
            if 18 <= edad <= 120:
                es_valido = True
            else:
                print("ERROR: La edad debe estar entre 18 y 120 años.")
                entrada = input("Ingrese edad nuevamente: ")
        else:
            print("ERROR: Ingrese un número entero válido.")
            entrada = input("Ingrese edad nuevamente: ")

    return int(entrada)


def pedir_monto_transferencia(saldo_disponible: float) -> float:
    """Pide un monto a transferir mayor a 0 y que no supere el saldo disponible."""
    entrada = input("Ingrese monto a transferir: $")
    es_valido = False

    while not es_valido:
        puntos = 0
        solo_numeros = True

        for char in entrada:
            if char == ".":
                puntos += 1
            elif not es_digito(char):
                solo_numeros = False

        if solo_numeros and puntos <= 1 and len(entrada) > 0:
            monto = float(entrada)
            if monto <= 0:
                print("ERROR: El monto debe ser mayor a 0.")
                entrada = input("Ingrese monto a transferir nuevamente: $")
            elif monto > saldo_disponible:
                print(f"ERROR: Saldo insuficiente. Saldo disponible: ${saldo_disponible:.2f}")
                entrada = input("Ingrese monto a transferir nuevamente: $")
            else:
                es_valido = True
        else:
            print("ERROR: Ingrese un monto numérico válido.")
            entrada = input("Ingrese monto a transferir nuevamente: $")

    return float(entrada)


def pedir_confirmacion_clave(clave_correcta: str) -> bool:
    """
    Solicita la clave del usuario para autorizar una transferencia o consulta.
    Permite hasta 3 intentos fallidos.
    Devuelve True si la clave es correcta o False si agota los intentos.
    """
    intentos = 3
    clave_valida = False

    while intentos > 0 and not clave_valida:
        clave_ingresada = input(f"Ingrese su clave para confirmar (Intentos restantes {intentos}): ")

        if clave_ingresada == clave_correcta:
            clave_valida = True
        else:
            intentos -= 1
            if intentos > 0:
                print("ERROR: Clave incorrecta.")
            else:
                print("ERROR: Has superado el límite de 3 intentos fallidos.")

    return clave_valida


def pedir_opcion_menu() -> int:
    """Pide y valida que la opción elegida sea un entero entre 1 y 4."""
    entrada = input("Su opcion: ")
    es_valido = False

    while not es_valido:
        if es_cadena_numerica(entrada):
            opcion = int(entrada)
            if 1 <= opcion <= 4:
                es_valido = True
            else:
                print("ERROR: Opción inválida. Ingrese un número del 1 al 4.")
                entrada = input("Su opcion: ")
        else:
            print("ERROR: Debe ingresar un valor numérico.")
            entrada = input("Su opcion: ")

    return int(entrada)


def pedir_confirmacion_si_no(mensaje: str) -> bool:
    """Solicita respuesta 'S' o 'N' al usuario y devuelve True si confirma."""
    respuesta = input(mensaje)
    confirmado = False

    while respuesta != "S" and respuesta != "s" and respuesta != "N" and respuesta != "n":
        print("ERROR: Por favor ingrese 'S' para Sí o 'N' para No.")
        respuesta = input(mensaje)

    if respuesta == "S" or respuesta == "s":
        confirmado = True

    return confirmado


def pedir_fecha_nacimiento() -> str:
    """
    Pide y valida una fecha de nacimiento en formato DD-MM-YYYY.
    Verifica formato y valores numéricos.
    """
    fecha = input("Ingrese fecha de nacimiento (DD-MM-YYYY): ")
    es_valida = False

    while not es_valida:
        if len(fecha) == 10 and fecha[2] == "-" and fecha[5] == "-":
            dia_str = fecha[0:2]
            mes_str = fecha[3:5]
            anio_str = fecha[6:10]

            if es_cadena_numerica(dia_str) and es_cadena_numerica(mes_str) and es_cadena_numerica(anio_str):
                dia = int(dia_str)
                mes = int(mes_str)
                anio = int(anio_str)

                if (1 <= dia <= 31) and (1 <= mes <= 12) and (1900 <= anio <= 2026):
                    es_valida = True

        if not es_valida:
            print("ERROR: Fecha inválida. Debe tener el formato DD-MM-YYYY (ej. 15-05-1995).")
            fecha = input("Ingrese fecha de nacimiento nuevamente (DD-MM-YYYY): ")

    return fecha
