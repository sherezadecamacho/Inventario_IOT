import os
from datetime import date
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from app.servicio import servicios as S
from app.dao.dao import InsumoDAO, ProveedorDAO, MovimientoDAO, GestionUsuarioDAO, ReporteDAO, GestionProveedorDAO, EdicionUsuarioDAO

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-cambiar")

@app.template_filter("cop")
def cop(valor):
    return "${:,.0f}".format(valor).replace(",", ".")
def requiere(*roles):
    def deco(f):
        @wraps(f)
        def w(*a, **k):
            if "usuario" not in session: return redirect(url_for("login"))
            if roles and session["rol"] not in roles:
                flash("No tienes permiso para esta función.", "danger"); return redirect(url_for("inventario"))
            return f(*a, **k)
        return w
    return deco

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = S.autenticar(request.form["usuario"].strip(), request.form["clave"])
        if u:
            session.update(usuario=u["nombre"], id=u["id_usuario"], rol=u["nombre_rol"]); return redirect(url_for("inventario"))
        flash("Identificación o contraseña incorrecta.", "danger")
    return render_template("login.html")

@app.route("/salir")
def salir(): session.clear(); return redirect(url_for("login"))

@app.route("/inventario")
@requiere()
def inventario(): return render_template("inventario.html", insumos=S.inventario())

def _datos():
    f = request.form
    if not f["nombre"].strip() or not f["unidad"].strip(): raise ValueError("Nombre y unidad son obligatorios.")
    try: cantidad, minimo, precio = int(f["cantidad"]), int(f["minimo"]), float(f["precio"])
    except ValueError: raise ValueError("Revisa los datos numéricos.")
    if cantidad < 0 or minimo < 0 or precio < 0: raise ValueError("Los valores no pueden ser negativos.")
    prov = f["proveedor"] or None
    if prov == "otros":
        prov = S.crear_proveedor(f.get("p_nombre", ""), f.get("p_telefono", ""), f.get("p_correo", ""), f.get("p_direccion", ""))
    return (f["nombre"].strip(), cantidad, f["unidad"].strip(), minimo, precio, f["vence"] or None, prov)

@app.route("/insumo/nuevo", methods=["GET", "POST"])
@app.route("/insumo/<int:id>", methods=["GET", "POST"])
@requiere()
def insumo(id=None):
    if request.method == "POST":
        try:
            InsumoDAO.actualizar(_datos(), id) if id else InsumoDAO.crear(_datos())
            flash("Insumo guardado.", "success"); return redirect(url_for("inventario"))
        except ValueError as e: flash(str(e), "danger")
    return render_template("insumo_form.html", i=InsumoDAO.obtener(id) if id else None, proveedores=ProveedorDAO.listar())

@app.route("/insumo/<int:id>/eliminar", methods=["POST"])
@requiere("Administrador")
def eliminar(id):
    try: InsumoDAO.eliminar(id); flash("Insumo eliminado.", "success")
    except Exception: flash("No se puede eliminar: tiene movimientos registrados.", "danger")
    return redirect(url_for("inventario"))

@app.route("/movimientos", methods=["GET", "POST"])
@requiere()
def movimientos():
    if request.method == "POST":
        try:
            S.registrar_movimiento(int(request.form["insumo"]), request.form["tipo"], int(request.form["cantidad"]), session["id"])
            flash("Movimiento registrado.", "success")
        except (ValueError, KeyError) as e: flash(str(e) or "Datos inválidos.", "danger")
        return redirect(url_for("movimientos"))
    hoy = date.today().isoformat()
    desde, hasta = request.args.get("desde", hoy[:8] + "01"), request.args.get("hasta", hoy)
    return render_template("movimientos.html", insumos=S.inventario(), historial=MovimientoDAO.listar(desde, hasta), desde=desde, hasta=hasta)

@app.route("/alertas")
@requiere()
def alertas(): return render_template("alertas.html", alertas=S.alertas())

@app.route("/usuarios", methods=["GET", "POST"])
@requiere("Administrador")
def usuarios():
    if request.method == "POST":
        try:
            S.crear_usuario(request.form["nombre"], request.form["usuario"], request.form["clave"], int(request.form["rol"]))
            flash("Usuario creado.", "success")
        except ValueError as e: flash(str(e), "danger")
        return redirect(url_for("usuarios"))
    return render_template("usuarios.html", usuarios=GestionUsuarioDAO.listar())

@app.route("/usuarios/<int:id>/eliminar", methods=["POST"])
@requiere("Administrador")
def eliminar_usuario(id):
    if id == session["id"]: flash("No puedes eliminar tu propio usuario.", "danger")
    else:
        try: GestionUsuarioDAO.eliminar(id); flash("Usuario eliminado.", "success")
        except Exception: flash("No se puede eliminar: tiene movimientos registrados.", "danger")
    return redirect(url_for("usuarios"))

@app.route("/reportes")
@requiere()
def reportes(): return render_template("reportes.html", agotados=ReporteDAO.agotados())
@app.route("/proveedores", methods=["GET", "POST"])
@requiere()
def proveedores():
    if request.method == "POST":
        try:
            S.crear_proveedor(request.form["nombre"], request.form["telefono"], request.form["correo"], request.form["direccion"])
            flash("Proveedor registrado.", "success")
        except ValueError as e: flash(str(e), "danger")
        return redirect(url_for("proveedores"))
    return render_template("proveedores.html", proveedores=ProveedorDAO.listar())

@app.route("/proveedores/<int:id>")
@requiere()
def proveedor_detalle(id):
    p = GestionProveedorDAO.obtener(id)
    if not p:
        flash("Proveedor no encontrado.", "danger"); return redirect(url_for("proveedores"))
    return render_template("proveedor_detalle.html", p=p, insumos=GestionProveedorDAO.insumos(id))
@app.route("/usuarios/<int:id>/editar", methods=["GET", "POST"])
@requiere("Administrador")
def editar_usuario(id):
    u = EdicionUsuarioDAO.obtener(id)
    if not u:
        flash("Usuario no encontrado.", "danger"); return redirect(url_for("usuarios"))
    if request.method == "POST":
        try:
            S.editar_usuario(id, request.form["nombre"], int(request.form["rol"]), session["id"])
            if id == session["id"]: session["usuario"] = request.form["nombre"].strip()
            flash("Usuario actualizado.", "success"); return redirect(url_for("usuarios"))
        except ValueError as e: flash(str(e), "danger")
    return render_template("usuario_editar.html", u=u)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)  # accesible desde la LAN
