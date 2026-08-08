#modulo_conexion_sql.py
import os
import mysql.connector
from mysql.connector import Error
from tkinter import messagebox
from dotenv import load_dotenv

#cargar variables de entorno desde el archivo .env
load_dotenv()


class ConexionMySQL:
    """Clase para manejar la conexión a la base de datos MySQL de forma reutilizable"""

    #variable de clase para mantener una unica (patron de diseño singleton
    _instancia = None

    def __new__(cls, *args, **kwargs):
        """Implementación del patrón Singleton para asegurar una única instancia de la clase"""
        if not cls._instancia:
            cls._instancia = super().__new__(cls)
        return cls._instancia
    

    def __init__(self):
        """Inicializa la conexión a la base de datos utilizando variables de entorno"""
        self.host = os.getenv('DB_HOST', 'localhost')
        self.database = os.getenv('DB_NAME', 'administracion')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', 'mysql12345')
        self.connection = None

    def conectar(self):
        """Establece la conexión a la base de datos MySQL"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            if self.connection.is_connected():
                return self.connection
        except Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: '\n{e}'")
            return None
        
        
        
    def ejecutar_consulta(self, query, params = None):
        """Ejecuta una consulta insert, update o delete en la base de datos y devuelve el cursor"""
        if not self.connection or not self.connection.is_connected():
            self.conectar()
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params or())
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            messagebox.showerror("Error SQL", f"No se pudo ejecutar la consulta: '\n{e}'")
            return False
        
    def obtener_datos(self, query, params = None):
        """Ejecuta una consulta select en la base de datos y devuelve los resultados"""
        if not self.connection or not self.connection.is_connected():
            self.conectar()
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or())
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            messagebox.showerror("Error SQL", f"No se pudo obtener los datos: '\n{e}'")
            return []
        
    def cerrar_conexion(self):
        """Cierra la conexión a la base de datos"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            
            