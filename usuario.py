import random

def generar_usuarios_servicio():
    usuarios = []
    for i in range(1, 11):
        consumos = []
        for _ in range(30):
            consumos.append(random.randint(50, 500))
        estado = 'ACTIVO' if random.random() > 0.2 else 'SUSPENDIDO'
        usuarios.append({
            'id': i,
            'nombre': f'Usuario{i}',
            'documento': f'DOC{i:04d}',
            'estrato': random.randint(1, 6),
            'consumoEnergetico': consumos,
            'estado': estado
        })
    return usuarios

def consumo_total(usuario):
    total = 0
    for v in usuario['consumoEnergetico']:
        total += v
    return total

def ordenar_por_consumo(usuarios):
    usuarios.sort(key=consumo_total)

def mostrar_usuarios(usuarios):
    for u in usuarios:
        print(f"{u['id']} {u['nombre']} {consumo_total(u)}kWh {u['estado']}")

def agregar_usuario(usuarios):
    max_id = 0
    for u in usuarios:
        if u['id'] > max_id:
            max_id = u['id']
    nid = max_id + 1
    nombre = input('Nombre: ')
    doc = input('Documento: ')
    try:
        estrato = int(input('Estrato (1-6): '))
    except:
        estrato = 1
    consumos = []
    for _ in range(30):
        consumos.append(random.randint(50, 500))
    usuarios.insert(0, {'id': nid, 'nombre': nombre, 'documento': doc, 'estrato': estrato, 'consumoEnergetico': consumos, 'estado': 'ACTIVO'})
    print('Usuario agregado')

def eliminar_por_id(usuarios):
    try:
        nid = int(input('ID a eliminar: '))
    except:
        print('ID inválido')
        return
    for u in usuarios:
        if u['id'] == nid:
            usuarios.remove(u)
            print('Usuario eliminado')
            return
    print('ID no encontrado')

def eliminar_ultimo(usuarios):
    if usuarios:
        usuarios.pop()
        print('Último usuario eliminado')
    else:
        print('Lista vacía')