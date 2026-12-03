"""
Módulo: salidas.py
Descripción: Presentación y formateo de datos por pantalla con print().
"""
import funciones

def mostrar_bienvenida() -> None:
    """Muestra el nombre del sistema, su descripción y objetivo inicial."""
    print("==================================================")
    print("             === Bienvenido a WalletUTN ===")
    print("==================================================")
    print("Una billetera virtual para gestionar tu dinero de forma simple.")
    print("Su objetivo es realizar transferencias entre usuarios de forma dinámica.\n")


def mostrar_encabezado_menu(nombre: str, apellido: str, saldo: float) -> None:
    """Muestra el saludo personalizado con nombre, apellido y saldo disponible."""
    print("\n==================================================")
    print(f"BIENVENIDO : {nombre} {apellido}")
    print(f"SU SALDO ACTUAL ES DE: $ {saldo:.2f}")
    print("SELECCIONE LAS OPCIONES PARA INTERACTUAR CON EL SISTEMA")
    print("==================================================")
    print("1. Ver datos personales")
    print("2. Transferir dinero")
    print("3. Ver historial de transferencias")
    print("4. Salir")


def mostrar_encabezado_menu_admin(nombre_usuario: str) -> None:
    """Muestra el panel de control exclusivo para administradores."""
    print("\n==================================================")
    print(f"PANEL DE ADMINISTRACIÓN | Usuario: {nombre_usuario}")
    print("==================================================")
    print("1. Agregar usuario cliente")
    print("2. Eliminar usuario cliente")
    print("3. Mostrar las mejores transferencias (Top 5)")
    print("4. Salir")


def mostrar_datos_personales_dict(usuario: dict) -> None:
    """Muestra todas las claves del diccionario excepto la clave y calcula la edad."""
    print("\n--- DATOS PERSONALES DEL CLIENTE ---")
    for clave, valor in usuario.items():
        if clave != "clave":
            print(f"• {clave.capitalize():<18}: {valor}")

    if "fecha_nacimiento" in usuario:
        edad_calculada = funciones.calcular_edad(usuario["fecha_nacimiento"])
        print(f"• Edad calculada    : {edad_calculada} años")
    print("------------------------------------")


def mostrar_resultado_transferencia(exito: bool, destino: str, monto: float, saldo_restante: float) -> None:
    """Muestra el comprobante o resultado final de la operación."""
    if exito:
        print("\n==================================================")
        print("          ¡TRANSFERENCIA EXITOSA!")
        print("==================================================")
        print(f"• Destino         : {destino}")
        print(f"• Monto Enviado   : $ {monto:.2f}")
        print(f"• Saldo Restante  : $ {saldo_restante:.2f}")
        print("--------------------------------------------------\n")
    else:
        print("\n--------------------------------------------------")
        print("  OPERACIÓN CANCELADA")
        print("--------------------------------------------------\n")


def mostrar_historial_filtrado(lista_filtrada: list, cbu_propio: str) -> None:
    """Muestra la tabla de transferencias indicando si fue enviada o recibida."""
    print("\n==================================================")
    print("           HISTORIAL DE TRANSFERENCIAS")
    print("==================================================")

    if len(lista_filtrada) == 0:
        print("No se registraron transferencias para su CBU.")
    else:
        print(f"{'N°':<4} | {'TIPO':<10} | {'FECHA Y HORA':<19} | {'CBU CONTRAPARTE':<22} | {'MONTO':<10}")
        print("-" * 75)

        for i in range(len(lista_filtrada)):
            t = lista_filtrada[i]
            if t["cbu_origen"] == cbu_propio:
                tipo = "ENVIADA"
                contraparte = t["cbu_destino"]
            else:
                tipo = "RECIBIDA"
                contraparte = t["cbu_origen"]

            print(f"{i + 1:<4} | {tipo:<10} | {t['fecha']:<19} | {contraparte:<22} | $ {t['monto']:<8.2f}")


def mostrar_estadisticas_transferencias(estadisticas: list, cantidad_transf: int) -> None:
    """
    Muestra los 4 indicadores estadísticos calculados en funciones.py.
    Recibe la lista: [total, val_maximo, val_minimo, promedio]
    """
    if cantidad_transf > 0:
        tot_monto = estadisticas[0]
        max_monto = estadisticas[1]
        min_monto = estadisticas[2]
        prom_monto = estadisticas[3]

        print("\n--------------------------------------------------")
        print("          RESUMEN ESTADÍSTICO DE OPERACIONES")
        print("--------------------------------------------------")
        print(f"• Total transferencias realizadas : {cantidad_transf}")
        print(f"• Monto total transferido         : $ {tot_monto:.2f}")
        print(f"• Transferencia de mayor monto    : $ {max_monto:.2f}")
        print(f"• Transferencia de menor monto    : $ {min_monto:.2f}")
        print(f"• Monto promedio por operación   : $ {prom_monto:.2f}")
        print("--------------------------------------------------\n")


def mostrar_top_transferencias(lista_ordenada: list) -> None:
    """Muestra las primeras 5 transferencias con mayor monto de la lista ordenada."""
    cantidad = len(lista_ordenada)
    limite = 5
    if cantidad < 5:
        limite = cantidad

    print("\n==================================================")
    print("      TOP 5 TRANSFERENCIAS DE MAYOR MONTO")
    print("==================================================")

    if limite == 0:
        print("No hay transferencias registradas en el sistema.")
    else:
        print(f"{'POS':<4} | {'FECHA Y HORA':<19} | {'CBU ORIGEN':<22} | {'CBU DESTINO':<22} | {'MONTO':<10}")
        print("-" * 90)

        for i in range(limite):
            t = lista_ordenada[i]
            print(f"{i + 1:<4} | {t['fecha']:<19} | {t['cbu_origen']:<22} | {t['cbu_destino']:<22} | $ {t['monto']:<8.2f}")
    print("--------------------------------------------------\n")
