import random
import time
print('Bienvenido de nuevo , soy su asistente virtual')
time.sleep(1)
id = 'sonic'
usuario = input('Porfavor, introduzca el usuario ')
time.sleep(1)
if id == usuario:
    time.sleep(1)
    password = 'gato'
    keyword = input('Ahora introduzca la contraseña ')
    while keyword != password :
        print('Contraseña incorrecta ')
        keyword = input('Ponga la contraseña de nuevo ')
    else:
        nombre = input('Bienvenido de nuevo,¿como quieres que te llame ? ')
        time.sleep(1)
        print(f'Bienvenido,{nombre}')
        time.sleep(1)
        edad = int(input('Cuantos años tienes '))
        if edad < 18:
            time.sleep(1)
            print('No tienes la edad adecuada ')

        else:
            salir = False
            time.sleep(1)
            print('Acceso permitido ')
            time.sleep(1)
            print('Que quieres hacer ')
            while salir == False:
                time.sleep(1)
                eleccion = int(input( '0,jugar al cara o cruz; 1, jugar al piedra papel o tijera ; 2,realizar la tabla de multiplicar de un numero   ;3 hacer un calculo matematico o 4 para finalizar la accion  '))
                if eleccion == 0:
                    list = ['Cara', 'Cruz']
                    time.sleep(1)
                    print('Crees que eres capaz de ganarme en cara o cruz?,haz tu eleccion')
                    time.sleep(1)
                    name = int(input('1 = Cara y 2 = Cruz'))
                    time.sleep(1)
                    name2 = random.randint(1, 2)
                    time.sleep(1)
                    if name == name2:
                        time.sleep(1)
                        print('Ganaste')
                    else:
                        time.sleep(1)
                        print('Perdiste')
                elif eleccion == 1:
                    list = [' Piedra ', 'Papel', 'Tijera']
                    print('Crees que eres capaz de ganarme en el magnífico juego de piedra, papel o tijera,ya lo veremos...')
                    name = int(input('1 = piedra, 2  = papel y 3= tijeras')) - 1
                    print(f'elegiste {list[name]}')
                    time.sleep(2)
                    name2 = random.randint(0, len(list) - 1)
                    print(f'yo escogí {list[name2]}')
                    time.sleep(2)
                    if name == name2:
                        print('Empatamos')
                    elif (name == 0 and name2 == 2) or (name == 2 and name2 == 1) or (name == 1 and name2 == 0):
                        time.sleep(1)
                        print('Ganaste')
                    else:
                        time.sleep(1)
                        print('Perdiste')
                elif eleccion == 2 :
                    number = int(input('Dime que numero quieres su tabla de multiplicar'))
                    time.sleep(2)
                    for i in range(1,11):
                        print(number * i)

                elif eleccion == 3:
                    calculo = int(input('Si quieres una suma,seleccione 1 ; si es una resta , seleccione 2;si es una multiplicacion, seleccione 3 y para hacer una division, seleccione 4'))
                    numero1 = int(input('Dime el primer numero'))
                    time.sleep(1)
                    numero2 = int(input('Dime el segundo numero '))
                    time.sleep(1)
                    if calculo == 1:
                        time.sleep(1)
                        print(numero1 + numero2)
                    elif calculo == 2:
                        time.sleep(1)
                        print(numero1 - numero2)
                    elif calculo == 3:
                        time.sleep(1)
                        print(numero1 * numero2)
                    else:
                        time.sleep(1)
                        print(numero1 / numero2)
                else :
                    time.sleep(1)
                    print('Hasta luego')
                    salir = True

else:
    print('Acceso denegado ')
