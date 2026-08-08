#importacion de librerias
import customtkinter as ctk

#temas y apariencia
ctk.set_appearance_mode("light")  # Modos: "System" (default), "light", "dark"
ctk.set_default_color_theme("green")  # Temas: "blue" (default), "green", "dark-blue"

#definir funcion 
def button_callback():
    print("Botón presionado")

app = ctk.CTk()  # Crear ventana principal
app.geometry("400x150")  # Tamaño de la ventana

button = ctk.CTkButton(app, text="Presionar", command=button_callback)
button.pack(padx=20, pady=20)  # Empaquetar el botón con un margen

app.mainloop()  # Iniciar el bucle principal de la aplicación