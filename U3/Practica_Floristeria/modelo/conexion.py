import mysql.connector
from mysql.connector import Error


class ConexionDB:
    HOST = "localhost"
    USER = "root"
    PASSWORD = ""
    DATABASE = "floristeria"

    @staticmethod
    def conectar():
        try:
            conexion = mysql.connector.connect(
                host=ConexionDB.HOST,
                user=ConexionDB.USER,
                password=ConexionDB.PASSWORD,
                database=ConexionDB.DATABASE,
            )
            if conexion.is_connected():
                return conexion
        except Error as error:
            print("Error en la conexión con MySQL:", error)
        return None
