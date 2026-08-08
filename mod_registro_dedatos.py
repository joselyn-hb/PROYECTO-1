#creamos un diccionario para almacenar los registros de datos de los usuarios
registros_datos = {}

def registrar_datos():
    titulo = (
        '+' + '-' *30 + '+' + '\n'+
        '| Modulo | Registro| de Datos |' + '\n' +
        '+' +  '-'  * 30 + '+'
    )
    print(titulo)
    #input para ingreso de datos por teclado
    usuario = input ("Ingrese su nombre de usuario: ")
    contraseña = input ("Ingrese su contraseña: ")
    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    correo = input("Ingrese su correo electrónico: ")
    telefono = input("Ingrese su numero de telefono: ")

    #guardamos los datos ingresados , en el diccionario
    registros_datos[usuario] = {
        "contraseña": contraseña,
        "nombre": nombre,
        "correo": correo,
        "apellido": apellido,
        "telefono": telefono,


    }

    print("Datos registrados exitosamente")
    input("presione enter para continuar")
    return registros_datos

def mostrar_registros():
    titulo =(
          '+' + '-' *30 + '+' + '\n'+
        '| Modulo | Mostrar registros |' + '\n' +
        '+' +  '-'  * 30 + '+'
    )
    print(titulo)
    if not registros_datos:
        print ("No hay registros de datos disponibles")
    else:
        for usuario, datos in registros_datos.items():
            print(f"usuario: {usuario}")
            print(f"nombre:{datos['nombre']} {datos['apellido']}")
            print(f"correo: {datos['correo']}")
            print(f"telefono: {datos['telefono']}")
            print("-" * 30)

    input("Presione enter para continuar...")