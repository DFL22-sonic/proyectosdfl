#presentacion
import json
def presentacion():
    print('Bienvenido, soy su asistente virtual para utilizar mi programa debe registrarse o iniciar sesion con un usuario con su respectiva contraseña')
    eleccion = 4
    while eleccion != 3:
        eleccion = int(input('Marque 1, para registrar un nuevo usuario . Marque 2, para iniciar sesion. Marque 3 para cerrar el programa   '))
        if eleccion == 1:
            registro_de_usuario()
        elif eleccion == 2:
            inicio_de_sesion()
        else :
            print ('Hasta la proxima')

#registro de usuario
def registro_de_usuario():
    usuarios = {}
    print('Bienvenido al registro de usuario')
    cargar_usuario()
    usuario = input('Como quiere llamar a tu usuario')
    if usuario in usuarios:
        print('Ya se encuentra este usuario en uso  ')
        contraseña = input('Introduzca la contraseña para usar mi programa ')
        if contraseña == usuarios[contraseña]:
            print('Acceso permitido')


    else:
        contraseña = input('Y la contraseña  ')
        añadir_usuario(usuario , contraseña)
        print('Ya se encuentran usuarios registrados ')
def añadir_usuario(usuario, contraseña):
    global usuarios
    usuario[usuario] = contraseña
    grabar_usuario()
    print('Se ha añadido correctamente')
def grabar_usuario():
    with open('usuarios.json','w') as file:
        json.dump(usuarios,file)

#inicio de sesion
def inicio_de_sesion():
    print('Bienvenido al inicio de sesion ')
    if len(usuarios) == 0 :
        print('No hay usuarios registrados')

#cargar_usuario
def cargar_usuario():
    global usuario
    with open('usuarios.json','r') as file:
        usuario = json.load(file)

#programa principal
presentacion()