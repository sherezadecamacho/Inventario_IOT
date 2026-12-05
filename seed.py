"""Crea usuarios de prueba con contraseña cifrada (bcrypt). Ejecutar después de cargar los .sql"""
import bcrypt
from app.dao.dao import ejecutar
for nombre, usuario, clave, rol in [("Administrador","admin","admin123",1),("Encargado","encargado","enc123",2)]:
    h = bcrypt.hashpw(clave.encode(), bcrypt.gensalt()).decode()
    ejecutar("INSERT IGNORE INTO usuario (nombre,usuario,contrasena,id_rol) VALUES (%s,%s,%s,%s)", (nombre, usuario, h, rol))
print("Usuarios creados: admin/admin123 y encargado/enc123")
