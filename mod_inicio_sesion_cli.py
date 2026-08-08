#modulo inicio de sesion
from mod_limpiarpantalla import limpiar_pantalla
from mod_registro_dedatos import registros_datos

titulo =(
     '+' + '-' *30 + '+' + '\n'+
        '| Modulo | | Inicio de Sesion |' + '\n' +
        '+' +  '-'  * 30 + '+'
)
def inicio_sesion():
   #intentos de inicio de sesion
   intentos_maximos = 3
   intentos = 0
   sesion_exitosa = False

   while intentos < intentos_maximos and not sesion_exitosa:
      print(f'intento {intentos+ 1} de {intentos_maximos}')

      #entrada de datos por teclado
      usuario = input('ingrese usuario: ')
      contraseña = input('ingrese contraseña: ')
    
      # estructura condiciinal:
      if usuario in registros_datos:
         if contraseña == registros_datos[usuario]["contraseña"]:
            limpiar_pantalla()
            print(f'Inicio de sesión exitoso, bienbenido {usuario}')
            input('\nPresione "ENTER" para cintinuar...')
            return True
      
         else:
            print('Contraseña incorrecta')
            intentos += 1
      else:
         print('Usuario no encontrado')
         intentos +=1

      if intentos >= intentos_maximos:
         print('se alcanzó el númro de intentos. Su cuenta ha sido bloqueada temporalmente.')
         input('Presione "ENTER" para volver al menú..')
         return False

       


