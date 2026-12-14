from app.conexion.conexion_bd import ConexionBD

def consultar(sql, params=(), uno=False):
    con = ConexionBD().obtener(); cur = con.cursor(dictionary=True)
    cur.execute(sql, params); r = cur.fetchone() if uno else cur.fetchall()
    cur.close(); con.close(); return r

def ejecutar(sql, params=()):
    con = ConexionBD().obtener(); cur = con.cursor()
    cur.execute(sql, params); con.commit(); i = cur.lastrowid
    cur.close(); con.close(); return i

class UsuarioDAO:
    @staticmethod
    def por_usuario(u):
        return consultar("SELECT u.*, r.nombre_rol FROM usuario u JOIN rol r USING(id_rol) WHERE u.usuario=%s", (u,), True)

class ProveedorDAO:
    @staticmethod
    def listar(): return consultar("SELECT * FROM proveedor ORDER BY nombre")

class InsumoDAO:
    @staticmethod
    def listar(): return consultar("SELECT i.*, p.nombre AS proveedor FROM insumo i LEFT JOIN proveedor p USING(id_proveedor) ORDER BY i.nombre")
    @staticmethod
    def obtener(i): return consultar("SELECT * FROM insumo WHERE id_insumo=%s", (i,), True)
    @staticmethod
    def crear(d): ejecutar("INSERT INTO insumo (nombre,cantidad,unidad_medida,stock_minimo,precio,fecha_vencimiento,id_proveedor) VALUES (%s,%s,%s,%s,%s,%s,%s)", d)
    @staticmethod
    def actualizar(d, i): ejecutar("UPDATE insumo SET nombre=%s,cantidad=%s,unidad_medida=%s,stock_minimo=%s,precio=%s,fecha_vencimiento=%s,id_proveedor=%s WHERE id_insumo=%s", d + (i,))
    @staticmethod
    def eliminar(i): ejecutar("DELETE FROM insumo WHERE id_insumo=%s", (i,))

class MovimientoDAO:
    @staticmethod
    def registrar(id_insumo, tipo, cantidad, id_usuario):
        """Transacción: guarda el movimiento y actualiza el stock juntos."""
        con = ConexionBD().obtener(); cur = con.cursor()
        try:
            cur.execute("INSERT INTO movimiento (tipo_movimiento,cantidad,id_insumo,id_usuario) VALUES (%s,%s,%s,%s)", (tipo, cantidad, id_insumo, id_usuario))
            signo = "+" if tipo == "Entrada" else "-"
            cur.execute(f"UPDATE insumo SET cantidad = cantidad {signo} %s WHERE id_insumo=%s", (cantidad, id_insumo))
            con.commit()
        except Exception:
            con.rollback(); raise
        finally:
            cur.close(); con.close()
    @staticmethod
    def listar(desde, hasta):
        return consultar("""SELECT m.fecha, i.nombre AS insumo, m.tipo_movimiento, m.cantidad, u.nombre AS usuario FROM movimiento m
            JOIN insumo i USING(id_insumo) JOIN usuario u USING(id_usuario) WHERE DATE(m.fecha) BETWEEN %s AND %s ORDER BY m.fecha DESC""", (desde, hasta))

class GestionUsuarioDAO:
    @staticmethod
    def listar():
        return consultar("SELECT u.id_usuario, u.nombre, u.usuario, r.nombre_rol FROM usuario u JOIN rol r USING(id_rol) ORDER BY u.nombre")
    @staticmethod
    def crear(nombre, usuario, hash_clave, id_rol):
        ejecutar("INSERT INTO usuario (nombre,usuario,contrasena,id_rol) VALUES (%s,%s,%s,%s)", (nombre, usuario, hash_clave, id_rol))
    @staticmethod
    def eliminar(i): ejecutar("DELETE FROM usuario WHERE id_usuario=%s", (i,))

class ReporteDAO:
    @staticmethod
    def agotados():
        return consultar("""SELECT i.nombre, i.unidad_medida, i.stock_minimo, p.nombre AS proveedor,
            (SELECT MAX(m.fecha) FROM movimiento m WHERE m.id_insumo=i.id_insumo AND m.tipo_movimiento='Salida') AS ultima_salida
            FROM insumo i LEFT JOIN proveedor p USING(id_proveedor) WHERE i.cantidad=0 ORDER BY i.nombre""")

class GestionProveedorDAO:
    @staticmethod
    def obtener(i): return consultar("SELECT * FROM proveedor WHERE id_proveedor=%s", (i,), True)
    @staticmethod
    def crear(d): return ejecutar("INSERT INTO proveedor (nombre,telefono,correo,direccion) VALUES (%s,%s,%s,%s)", d)
    @staticmethod
    def insumos(i): return consultar("SELECT nombre, cantidad, unidad_medida FROM insumo WHERE id_proveedor=%s ORDER BY nombre", (i,))
    @staticmethod
    def existe(nombre): return consultar("SELECT 1 FROM proveedor WHERE LOWER(nombre)=LOWER(%s)", (nombre,), True)

class EdicionUsuarioDAO:
    @staticmethod
    def obtener(i): return consultar("SELECT id_usuario, nombre, usuario, id_rol FROM usuario WHERE id_usuario=%s", (i,), True)
    @staticmethod
    def actualizar(i, nombre, id_rol): ejecutar("UPDATE usuario SET nombre=%s, id_rol=%s WHERE id_usuario=%s", (nombre, id_rol, i))
