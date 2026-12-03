"""
Módulo: main.py
Descripción: Punto de entrada del programa, controlando el flujo principal y la interacion con el usuario.
"""

import salidas
import funciones
import menu
import login


def ejecutar_programa() -> None:
    # 1. Bienvenida al sistema
    salidas.mostrar_bienvenida()

    # 2. Cargar listas de usuarios y transferencias desde archivos JSON
    lista_usuarios = funciones.leer_json("usuarios.json")
    lista_transferencias = funciones.leer_json("transferencias.json")

    # 3. Autenticación contra la lista de usuarios existente
    print("\n--- INICIO DE SESIÓN ---")
    usuario_logueado = login.iniciar_sesion(lista_usuarios, 6, 6)

    # 4. Evaluación del resultado de inicio de sesión
    if usuario_logueado is None:
        print("\nERROR: Se agotaron los intentos de inicio de sesión. El programa finalizará.")
    else:
        rol = usuario_logueado.get("rol")
        if rol == "cliente":
            menu.ejecutar_menu_cliente(usuario_logueado, lista_usuarios, lista_transferencias)
        elif rol == "administrador":
            menu.ejecutar_menu_admin(usuario_logueado, lista_usuarios, lista_transferencias)


if __name__ == "__main__":
    ejecutar_programa()
