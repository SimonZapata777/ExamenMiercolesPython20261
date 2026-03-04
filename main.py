import automatico
import usuario 
import generardato

def menu_principal(usuarios_servicio, registros):
    while True:
        print('\nMenú principal')
        print('1 Gestionar usuarios del servicio (lista de diccionarios)')
        print('2 Procesar 500 registros numéricos')
        print('3 Salir')
        opcion = input('> ')
        if opcion == '1':
            gestionar(usuarios_servicio)
        elif opcion == '2':
            generardato.procesar(registros)
        elif opcion == '3':
            return

def gestionar(usuarios_servicio):
    while True:
        print('\nGestionar usuarios')
        print('1 Mostrar usuarios')
        print('2 Ordenar usuarios por consumo de menor a mayor')
        print('3 Agregar usuario')
        print('4 Eliminar por id')
        print('5 Eliminar último')
        print('6 Volver')
        opcion = input('> ')
        if opcion == '1':
            usuario.mostrar_usuarios(usuarios_servicio)
        elif opcion == '2':
            usuario.ordenar_por_consumo(usuarios_servicio)
            print('Usuarios ordenados')
        elif opcion == '3':
            usuario.agregar_usuario(usuarios_servicio)
        elif opcion == '4':
            usuario.eliminar_por_id(usuarios_servicio)
        elif opcion == '5':
            usuario.eliminar_ultimo(usuarios_servicio)
        elif opcion == '6':
            break

def main():
    usuarios_servicio = usuario.generar_usuarios_servicio()
    registros = generardato.generar_500()
    while True:
        print('\nBienvenido')
        print('1 Registrar')
        print('2 Iniciar Sesion')
        print('3 Salir')
        opcion = input('> ')
        if opcion == '1':
            automatico.registrar_usuario()
        elif opcion == '2':
            ok = automatico.iniciar_sesion()
            if ok:
                menu_principal(usuarios_servicio, registros)
            else:
                return
        elif opcion == '3':
            return

main()