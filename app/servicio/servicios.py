from datetime import date, timedelta
import bcrypt
from app.dao.dao import UsuarioDAO, InsumoDAO, MovimientoDAO, GestionUsuarioDAO, GestionProveedorDAO, EdicionUsuarioDAO

def estado(i):
    hoy, v = date.today(), i["fecha_vencimiento"]
    if v and v < hoy: return "Vencido"
    if i["cantidad"] == 0: return "Agotado"
    if i["cantidad"] <= i["stock_minimo"]: return "Stock bajo"
    if v and v <= hoy + timedelta(days=30): return "Próximo a vencer"
    return "Normal"

def inventario():
    lista = InsumoDAO.listar()
    for i in lista: i["estado"] = estado(i)
    return lista

def alertas(): return [i for i in inventario() if i["estado"] != "Normal"]

def autenticar(usuario, clave):
    u = UsuarioDAO.por_usuario(usuario)
    if u and bcrypt.checkpw(clave.encode(), u["contrasena"].encode()): return u
    return None

def registrar_movimiento(id_insumo, tipo, cantidad, id_usuario):
    if cantidad <= 0: raise ValueError("La cantidad debe ser un número positivo.")
    insumo = InsumoDAO.obtener(id_insumo)
    if tipo == "Salida" and cantidad > insumo["cantidad"]:
        raise ValueError(f"No hay stock suficiente. Disponible: {insumo['cantidad']}.")
    MovimientoDAO.registrar(id_insumo, tipo, cantidad, id_usuario)

def crear_usuario(nombre, usuario, clave, id_rol):
    nombre, usuario = nombre.strip(), usuario.strip()
    if not nombre or not usuario or len(clave) < 6:
        raise ValueError("Nombre, identificación y contraseña (mínimo 6 caracteres) son obligatorios.")
    if UsuarioDAO.por_usuario(usuario):
        raise ValueError("Esa identificación ya existe.")
    hash_clave = bcrypt.hashpw(clave.encode(), bcrypt.gensalt()).decode()
    GestionUsuarioDAO.crear(nombre, usuario, hash_clave, id_rol)

def crear_proveedor(nombre, telefono, correo, direccion):
    nombre, telefono, correo = nombre.strip(), telefono.strip(), correo.strip()
    if not nombre: raise ValueError("El nombre del proveedor es obligatorio.")
    if telefono and not telefono.isdigit(): raise ValueError("El teléfono solo debe tener números.")
    if correo and "@" not in correo: raise ValueError("El correo no es válido.")
    if GestionProveedorDAO.existe(nombre): raise ValueError("Ese proveedor ya existe.")
    return GestionProveedorDAO.crear((nombre, telefono or None, correo or None, direccion.strip() or None))

def editar_usuario(id_usuario, nombre, id_rol, id_sesion):
    nombre = nombre.strip()
    if not nombre: raise ValueError("El nombre es obligatorio.")
    actual = EdicionUsuarioDAO.obtener(id_usuario)
    if not actual: raise ValueError("Usuario no encontrado.")
    if id_usuario == id_sesion and id_rol != actual["id_rol"]:
        raise ValueError("No puedes cambiar tu propio rol.")
    EdicionUsuarioDAO.actualizar(id_usuario, nombre, id_rol)