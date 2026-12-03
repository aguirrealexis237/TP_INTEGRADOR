"""
Módulo: funciones.py
Descripción: Procesamiento algorítmico de datos y lógica del negocio.
             PROHIBIDO usar print() o input() en este módulo.
"""
import json
import random
from datetime import datetime

# --- LECTURA Y ESCRITURA JSON ---

def leer_json(nombre_archivo: str) -> list:
    """Lee y retorna la lista de diccionarios desde un archivo JSON."""
    data = []
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        data = json.load(archivo)
    return data


def guardar_json(nombre_archivo: str, datos) -> bool:
    """Guarda la lista de diccionarios formateada en el archivo JSON."""
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)
    return True


# --- OPERACIONES Y BÚSQUEDAS DE CLIENTE ---

def calcular_edad(fecha_nacimiento_str: str) -> int:
    """
    Recibe la fecha de nacimiento en formato 'DD-MM-YYYY'
    y calcula la edad exacta en años a la fecha actual.
    """
    fecha_nac = datetime.strptime(fecha_nacimiento_str, "%d-%m-%Y")
    hoy = datetime.now()
    edad = hoy.year - fecha_nac.year
    if (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day):
        edad -= 1
    return edad


def buscar_usuario_por_alias(lista_usuarios: list, alias_buscado: str) -> dict:
    """Recorre la lista de usuarios y devuelve el diccionario del alias que coincide."""
    usuario_encontrado = None
    for usuario in lista_usuarios:
        if usuario.get("alias") == alias_buscado:
            usuario_encontrado = usuario
    return usuario_encontrado


def buscar_usuario_por_nombre(lista_usuarios: list, nombre_usuario: str) -> dict:
    """Recorre la lista de usuarios y devuelve el diccionario del nombre_usuario que coincide."""
    usuario_encontrado = None
    for usuario in lista_usuarios:
        if usuario.get("nombre_usuario") == nombre_usuario:
            usuario_encontrado = usuario
    return usuario_encontrado


def existe_nombre_usuario(lista_usuarios: list, nombre_usuario: str) -> bool:
    """Verifica si un nombre de usuario ya está registrado en la lista."""
    existe = False
    for u in lista_usuarios:
        if u.get("nombre_usuario") == nombre_usuario:
            existe = True
    return existe


def existe_alias(lista_usuarios: list, alias: str) -> bool:
    """Verifica si un alias ya está registrado en la lista de usuarios."""
    existe = False
    for u in lista_usuarios:
        if u.get("alias") == alias:
            existe = True
    return existe


def procesar_transferencia_real(usuario_origen: dict, usuario_destino: dict, monto: float,
                                lista_usuarios: list, lista_transferencias: list) -> dict:
    """
    Realiza la transferencia real entre usuarios:
    1. Descuenta monto al origen.
    2. Suma monto al destino.
    3. Registra la transferencia en la lista.
    4. Persiste los cambios en usuarios.json y transferencias.json.
    """
    usuario_origen["saldo"] -= monto
    usuario_destino["saldo"] += monto

    ahora = datetime.now()
    fecha_formateada = ahora.strftime("%d-%m-%Y %H:%M:%S")

    nueva_transf = {
        "cbu_origen": usuario_origen["cbu"],
        "cbu_destino": usuario_destino["cbu"],
        "monto": monto,
        "fecha": fecha_formateada
    }

    lista_transferencias.append(nueva_transf)

    guardar_json("usuarios.json", lista_usuarios)
    guardar_json("transferencias.json", lista_transferencias)

    return nueva_transf


def filtrar_transferencias_por_cbu(lista_transferencias: list, cbu_usuario: str) -> list:
    """Retorna las transferencias donde el CBU coincide como origen o destino."""
    filtradas = []
    for transf in lista_transferencias:
        if transf.get("cbu_origen") == cbu_usuario or transf.get("cbu_destino") == cbu_usuario:
            filtradas.append(transf)
    return filtradas


def calcular_estadisticas_montos(lista_montos: list) -> list:
    """
    Recorre la lista de montos para calcular manualmente:
    - Total acumulado
    - Monto máximo
    - Monto mínimo
    - Promedio
    
    Devuelve una lista con los 4 resultados: [total, val_maximo, val_minimo, promedio].
    """
    cantidad = len(lista_montos)

    if cantidad == 0:
        resultados = [0.0, 0.0, 0.0, 0.0]
    else:
        total = 0.0
        val_maximo = lista_montos[0]
        val_minimo = lista_montos[0]

        for monto in lista_montos:
            total += monto
            if monto > val_maximo:
                val_maximo = monto
            if monto < val_minimo:
                val_minimo = monto

        promedio = total / cantidad
        resultados = [total, val_maximo, val_minimo, promedio]

    return resultados


# --- OPERACIONES DE ADMINISTRADOR ---

def generar_cbu_aleatorio(lista_usuarios: list) -> str:
    """
    Genera automáticamente un CBU único de 22 dígitos que empieza con '0'.
    Asegura que el número generado no coincida con ningún CBU existente.
    """
    cbu_unico = False
    nuevo_cbu = ""

    while not cbu_unico:
        cbu_temp = "0"
        for _ in range(21):
            digito = str(random.randint(0, 9))
            cbu_temp += digito

        coincidencia = False
        for usuario in lista_usuarios:
            if usuario.get("cbu") == cbu_temp:
                coincidencia = True

        if not coincidencia:
            nuevo_cbu = cbu_temp
            cbu_unico = True

    return nuevo_cbu


def agregar_usuario_cliente(lista_usuarios: list, nuevo_usuario: dict) -> bool:
    """Agrega el nuevo diccionario de usuario y persiste en usuarios.json."""
    lista_usuarios.append(nuevo_usuario)
    guardar_json("usuarios.json", lista_usuarios)
    return True


def eliminar_usuario_cliente(lista_usuarios: list, usuario_a_eliminar: dict) -> bool:
    """
    1. Genera un archivo de respaldo <nombre_usuario>.json.
    2. Elimina el diccionario de lista_usuarios.
    3. Persiste los cambios en usuarios.json.
    """
    nombre_usr = usuario_a_eliminar.get("nombre_usuario")
    nombre_archivo_backup = f"{nombre_usr}.json"

    guardar_json(nombre_archivo_backup, usuario_a_eliminar)
    lista_usuarios.remove(usuario_a_eliminar)
    guardar_json("usuarios.json", lista_usuarios)
    return True


def ordenar_transferencias_monto_desc(lista_transferencias: list) -> list:
    """
    Crea una copia de la lista de transferencias y la ordena de mayor a menor
    según el campo 'monto' mediante el algoritmo de Burbujeo (Bubble Sort).
    """
    copia_lista = []
    for elem in lista_transferencias:
        copia_lista.append(elem)

    n = len(copia_lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if copia_lista[j]["monto"] < copia_lista[j + 1]["monto"]:
                temp = copia_lista[j]
                copia_lista[j] = copia_lista[j + 1]
                copia_lista[j + 1] = temp

    return copia_lista
