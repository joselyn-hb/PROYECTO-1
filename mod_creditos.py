# Importamos modulos
from mod_fecha import fecha_año



# Definir funcion de creditos
def mostrar_creditos():
    año_actual = fecha_año  # Sin paréntesis, es una variable no una función
    python_hack = "J.Yelina"

    print(f"Créditos © {año_actual}\nDesarrollado por: {python_hack}\nTodos los derechos reservados.")

#mostrar_creditos()