#importar libreria customtkinter
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.patches import FancyArrowPatch
from matplotlib import patheffects as pe
import matplotlib.pyplot as plt
from mod_conexion_mysql import ConexionMySQL

#importar modulos
from mod_resource_path import resource_path

# temas y apariencia
ctk.set_appearance_mode("Dark")  # Modes: "System" (default), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (default), "green", "dark-blue"

# enlace o ruta de imagenes
icon = resource_path("static\\images\\logo_ico.ico")


class VentanaMenuPrincipal(ctk.CTk):
    def __init__(self, usuario=None, rol=None):
        super().__init__()
        self.usuario = usuario
        self.rol = rol
        self.title("Sistema de Gestion Unico")
        self.iconbitmap(icon)
        self.geometry("1280x720+0+0")
        self.resizable(True, True)
        self.grid_columnconfigure((0,1), weight=1)
        self.grid_rowconfigure((1, 2), weight=1)

        #funcion para ejecutar las opciones del menu principal
        def ejecutar_menu(self, opcion):
            if opcion == "Usuarios":
                pass #abrir ventana de usuarios
            elif opcion == "Productos":
                pass #abrir ventana de productos
            elif opcion == "Ventas":
                pass #abrir ventana de ventas
            elif opcion == "Exit":
                VentanaMenuPrincipal.destroy(self)

        """ Bloque de encabezados de la ventana de menu principal """

        self.navbar = ctk.CTkFrame(self, corner_radius=0)
        self.navbar.grid(row=0, column=0, columnspan=2, padx=15, pady=15, sticky="new")
        self.navbar.grid_columnconfigure(0, weight=1)
        self.navbar.grid_rowconfigure(0, weight=1)

        # PRIMER OPTION MENU (FILE)
        self.optiones_file = ["Usuarios","Productos", "Ventas", "Exit"]

        self.menu_opciones = ctk.CTkOptionMenu(self.navbar, values=self.optiones_file, command=ejecutar_menu, width=200)

        self.menu_opciones.set("Menu principal") #texto inicial
        self.menu_opciones.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        #label de bienvenida
        self.label_bienvenida = ctk.CTkLabel(self.navbar, 
                                             text=f'Bienvenido! {self.usuario}, Rol: {self.rol}',
                                             font=ctk.CTkFont(family="candara", size=16, weight="bold"),
                                             fg_color="#1400cc",
                                             #bg_color="dark-blue",
                                             corner_radius=5
                                             #height=20
                                             )
        self.label_bienvenida.grid(row=0, column=0, padx=5, pady=5, sticky="e")

        
        
        """"BLOQUE DEL DASHBOARD DE LA VENTANA DE MENU PRINCIPAL"""
        self.frame_grafico1= ctk.CTkFrame(self, fg_color="#02243F", corner_radius=20, border_width=1)
        self.frame_grafico1.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        self.frame_grafico2= ctk.CTkFrame(self, fg_color="#02243F", corner_radius=20, border_width=1)
        self.frame_grafico2.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

        self.frame_grafico3= ctk.CTkFrame(self, fg_color="#02243F", corner_radius=20, border_width=1)
        self.frame_grafico3.grid(row=1, rowspan=2, column=1, padx=10, pady=10, sticky="nsew")

        self.footer_label = ctk.CTkLabel(self,
                                           font=ctk.CTkFont(size=10, weight="bold"),
                                           text="Copyright © 2025 * Python Hack JHdez",
                                           corner_radius=5)
        self.footer_label.grid(row=3, column=0, columnspan=2, padx=10, pady=30, sticky="s")
#################################################################
""" Bloque de inicializacion de la ventana de menu principal """
#################################################################

if __name__ == "__main__":
    sgu = VentanaMenuPrincipal()
    sgu.mainloop()


