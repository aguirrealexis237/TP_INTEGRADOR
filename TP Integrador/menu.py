"""
Módulo: menu.py
Descripción: Control y flujo de menús según el rol ("cliente" o "administrador").
"""

import salidas
import entradas
import funciones
import login

def ejecutar_menu_cliente(usuario_logueado: dict, lista_usuarios: list, lista_transferencias: list) -> None:
    """Mantiene en ejecución el menú interactivo para usuarios con rol 'cliente'."""
    continuar = True

    while continuar:
        nombre = usuario_logueado["nombre"]
        apellido = usuario_logueado["apellido"]
        saldo = usuario_logueado["saldo"]

        salidas.mostrar_encabezado_menu(nombre, apellido, saldo)
        opcion = entradas.pedir_opcion_menu()

        if opcion == 1:
            # 1. Ver datos personales + edad calculada
            salidas.mostrar_datos_personales_dict(usuario_logueado)

        elif opcion == 2:
            # 2. Transferir dinero real
            print("\n--- REALIZAR TRANSFERENCIA ---")
            alias_destino = entradas.pedir_alias()

            if alias_destino == usuario_logueado["alias"]:
                print("ERROR: No podés transferirte dinero a vos mismo.")
            else:
                destinatario = funciones.buscar_usuario_por_alias(lista_usuarios, alias_destino)
                if destinatario is None:
                    print(f"ERROR: No se encontró ningún usuario con el alias '{alias_destino}'.")
                else:
                    monto = entradas.pedir_monto_transferencia(usuario_logueado["saldo"])
                    confirmar = entradas.pedir_confirmacion_si_no(
                        f"¿Confirmás transferir ${monto:.2f} a {destinatario['nombre']} {destinatario['apellido']}? (S/N): "
                    )

                    if confirmar:
                        funciones.procesar_transferencia_real(
                            usuario_logueado, destinatario, monto,
                            lista_usuarios, lista_transferencias
                        )
                        salidas.mostrar_resultado_transferencia(True, alias_destino, monto, usuario_logueado["saldo"])
                    else:
                        print("\nOperación cancelada por el usuario.")

        elif opcion == 3:
            # 3. Ver historial de transferencias y estadísticas
            cbu_propio = usuario_logueado["cbu"]
            filtradas = funciones.filtrar_transferencias_por_cbu(lista_transferencias, cbu_propio)

            salidas.mostrar_historial_filtrado(filtradas, cbu_propio)

            lista_montos = []
            for t in filtradas:
                lista_montos.append(t["monto"])

            stats = funciones.calcular_estadisticas_montos(lista_montos)
            salidas.mostrar_estadisticas_transferencias(stats, len(lista_montos))

        elif opcion == 4:
            print("\nGracias por utilizar WalletUTN. ¡Hasta luego!")
            continuar = False


def ejecutar_menu_admin(usuario_logueado: dict, lista_usuarios: list, lista_transferencias: list) -> None:
    """Mantiene en ejecución el menú interactivo para usuarios con rol 'administrador'."""
    continuar = True

    while continuar:
        salidas.mostrar_encabezado_menu_admin(usuario_logueado["nombre_usuario"])
        opcion = entradas.pedir_opcion_menu()

        if opcion == 1:
            print("\n--- ALTA DE NUEVO USUARIO CLIENTE ---")

            nombre_usr = entradas.pedir_nombre_usuario()
            while funciones.existe_nombre_usuario(lista_usuarios, nombre_usr):
                print(f"ERROR: El nombre de usuario '{nombre_usr}' ya existe. Ingrese otro.")
                nombre_usr = entradas.pedir_nombre_usuario()

            clave_plana = entradas.pedir_clave()
            saldo_inicial = entradas.pedir_saldo()

            cbu_generado = funciones.generar_cbu_aleatorio(lista_usuarios)
            print(f"-> CBU asignado automáticamente: {cbu_generado}")

            alias_usr = entradas.pedir_alias()
            while funciones.existe_alias(lista_usuarios, alias_usr):
                print(f"ERROR: El alias '{alias_usr}' ya pertenece a otro usuario. Ingrese otro.")
                alias_usr = entradas.pedir_alias()

            nombre = entradas.pedir_texto_solo_letras("Ingrese nombre (3 a 20 letras): ", 3, 20)
            apellido = entradas.pedir_texto_solo_letras("Ingrese apellido (3 a 20 letras): ", 3, 20)
            dni = entradas.pedir_dni()
            fecha_nacimiento = entradas.pedir_fecha_nacimiento()

            confirmar = entradas.pedir_confirmacion_si_no(
                f"¿Desea confirmar el registro del cliente {nombre} {apellido}? (S/N): "
            )

            if confirmar:
                clave_cifrada = login.codificar_dato(clave_plana)

                nuevo_cliente = {
                    "nombre_usuario": nombre_usr,
                    "clave": clave_cifrada,
                    "saldo": saldo_inicial,
                    "cbu": cbu_generado,
                    "alias": alias_usr,
                    "nombre": nombre,
                    "apellido": apellido,
                    "dni": dni,
                    "fecha_nacimiento": fecha_nacimiento,
                    "rol": "cliente"
                }

                funciones.agregar_usuario_cliente(lista_usuarios, nuevo_cliente)
                print(f"\n¡ÉXITO! Usuario '{nombre_usr}' registrado y guardado en usuarios.json.")
            else:
                print("\nAlta de usuario cancelada.")

        elif opcion == 2:
            print("\n--- BAJA DE USUARIO CLIENTE ---")
            nombre_usr_borrar = input("Ingrese el nombre de usuario cliente a eliminar: ")
            usuario_encontrado = funciones.buscar_usuario_por_nombre(lista_usuarios, nombre_usr_borrar)

            if usuario_encontrado is None:
                print(f"ERROR: No se encontró ningún usuario con el nombre '{nombre_usr_borrar}'.")
            elif usuario_encontrado.get("rol") != "cliente":
                print("ERROR: Solo se pueden eliminar usuarios con rol 'cliente'.")
            else:
                salidas.mostrar_datos_personales_dict(usuario_encontrado)
                confirmar = entradas.pedir_confirmacion_si_no(
                    f"¿Está seguro de ELIMINAR al usuario '{nombre_usr_borrar}'? (S/N): "
                )

                if confirmar:
                    funciones.eliminar_usuario_cliente(lista_usuarios, usuario_encontrado)
                    print(f"\n¡ÉXITO! Usuario '{nombre_usr_borrar}' eliminado.")
                    print(f"Respaldo generado en '{nombre_usr_borrar}.json' y usuarios.json actualizado.")
                else:
                    print("\nEliminación cancelada.")

        elif opcion == 3:
            transferencias_ordenadas = funciones.ordenar_transferencias_monto_desc(lista_transferencias)
            salidas.mostrar_top_transferencias(transferencias_ordenadas)

        elif opcion == 4:
            print("\nSaliendo del panel de administración. ¡Hasta luego!")
            continuar = False
