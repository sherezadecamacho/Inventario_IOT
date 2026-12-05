import os
import mysql.connector

class ConexionBD:
    """Singleton: una sola configuración de conexión hacia MySQL."""
    _instancia = None
    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.cfg = dict(host=os.getenv("DB_HOST", "localhost"), user=os.getenv("DB_USER", "root"),
                                      password=os.getenv("DB_PASSWORD", ""), database=os.getenv("DB_NAME", "mydb"))
        return cls._instancia
    def obtener(self):
        return mysql.connector.connect(**self.cfg)
