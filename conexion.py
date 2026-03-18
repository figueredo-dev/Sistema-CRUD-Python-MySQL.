import mysql.connector
from config import DB_CONFIG

class CConexion:
    @staticmethod
    def ConexionBaseDeDatos():
        try:
            conexion = mysql.connector.connect(**DB_CONFIG)
            return conexion
        except Exception as e:
            print(f"Error de conexión: {e}")
            return None