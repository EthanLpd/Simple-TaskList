lista = []

while True:
    print('\n LISTA DE TAREAS')
    print('1- añadir tarea')
    print('2- mostrar la lista')
    print('3- completar tarea')
    print('4- salir')
    print('*' * 32)
    opcion = int(input('Elige una opcion: '))

    if opcion == 1:
        nombre = input('Ingrese nombre de la tarea  : ')
        lista.append({'nombre': nombre, 'completada': False})
        print('Tarea', (nombre), 'añadida!')
        print('*' * 32)

    elif opcion == 2:
        if not lista:
            print('no tenes tareas pendientes')
        else:
            for i, tarea in enumerate(lista):
                estado = 'Completo' if tarea['completada'] else 'Incompleto'
                print(f"{i + 1}. {tarea['nombre']} [{estado}]")

    elif opcion == 3:
        if not lista:
            print('No hay tareas para completar')
        else:
            id_tarea = int(input('Número de tarea a completar: ')) - 1
            if 0 <= id_tarea < len(lista):
                lista[id_tarea]['completada'] = True
                print('¡Tarea marcada como completada!')
            else:
                print('Número de tarea inválido.')

    elif opcion == 4:
        print('chau')
        break
    else:
        print('Opción no válida. Intenta de nuevo.')
