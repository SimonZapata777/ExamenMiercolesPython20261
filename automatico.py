usuarios_registrados = []

def registrar_usuario():
    print('Registro de usuario')
    correo = input('Correo: ')
    clave = input('Contraseña: ')
    usuarios_registrados.append({'correo': correo, 'clave': clave})
    print('Registro exitoso')

def iniciar_sesion():
    if not usuarios_registrados:
        print('No hay usuarios registrados. Registrese.')
        registrar_usuario()
    intentos = 3
    while intentos > 0:
        correo = input('Correo: ')
        clave = input('Contraseña: ')
        i = 0
        encontrado = False
        while i < len(usuarios_registrados):
            u = usuarios_registrados[i]
            if u['correo'] == correo and u['clave'] == clave:
                encontrado = True
                break
            i += 1
        if encontrado:
            print('Login exitoso')
            return True
        intentos -= 1
        if intentos > 0:
            print('Credenciales incorrectas. Intentos restantes: ' + str(intentos))
    print('Cuenta bloqueada temporalmente')
    return False