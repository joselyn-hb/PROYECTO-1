#---------------------------------#
# Modulo para limpiar la pantalla #
#--------------------------------#

# importar libreria OS
import os

# funcion para limpiar la pantalla
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')
    