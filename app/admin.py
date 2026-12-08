from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user
from .extensions import db
from .models import Mascota, Usuario, Adopcion, Vacuna, Especie, Rol
from .utils import admin_required

bp = Blueprint("admin", __name__)


@bp.route("/")
@admin_required
def dashboard():
    stats = {
        "mascotas": Mascota.query.count(),
        "disponibles": Mascota.query.filter_by(estado="Disponible").count(),
        "postulantes": Adopcion.query.filter_by(estado="En espera").count(),
        "en_seguimiento": Adopcion.query.filter_by(estado="Aprobada").count(),
        "adoptadas": Mascota.query.filter_by(estado="Adoptado").count(),
        "usuarios": Usuario.query.count(),
    }
    por_especie = [
        (e.nombre, len(e.mascotas), sum(1 for m in e.mascotas if m.estado == "Adoptado"))
        for e in Especie.query.all()
    ]
    pendientes = (
        Adopcion.query.filter_by(estado="En espera").order_by(Adopcion.id.desc()).limit(5).all()
    )
    return render_template("admin/dashboard.html", stats=stats, por_especie=por_especie, pendientes=pendientes)


# ---------- Usuarios ----------
@bp.route("/usuarios")
@admin_required
def usuarios():
    return render_template("admin/usuarios.html", usuarios=Usuario.query.order_by(Usuario.id).all())


@bp.route("/usuarios/<int:id>/editar", methods=["GET", "POST"])
@admin_required
def usuario_editar(id):
    usuario = db.get_or_404(Usuario, id)
    if request.method == "POST":
        usuario.nombre_completo = request.form["nombre_completo"].strip()
        usuario.telefono = request.form["telefono"].strip()
        usuario.direccion = request.form["direccion"].strip()
        db.session.commit()
        flash("Usuario actualizado.", "success")
        return redirect(url_for("admin.usuarios"))
    return render_template("admin/usuario_form.html", usuario=usuario)


@bp.route("/usuarios/<int:id>/bloquear", methods=["POST"])
@admin_required
def usuario_bloquear(id):
    usuario = db.get_or_404(Usuario, id)
    if usuario.id == current_user.id:
        flash("No puedes bloquear tu propia cuenta.", "warning")
    else:
        usuario.activo = not usuario.activo
        db.session.commit()
        flash("Usuario desbloqueado." if usuario.activo else "Usuario bloqueado.", "info")
    return redirect(url_for("admin.usuarios"))


# ---------- Vacunas ----------
@bp.route("/vacunas")
@admin_required
def vacunas():
    return render_template("admin/vacunas.html", vacunas=Vacuna.query.order_by(Vacuna.nombre).all())


@bp.route("/vacunas/nueva", methods=["GET", "POST"])
@admin_required
def vacuna_nueva():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        if Vacuna.query.filter_by(nombre=nombre).first():
            flash("Esa vacuna ya existe.", "danger")
        else:
            db.session.add(Vacuna(nombre=nombre, descripcion=request.form["descripcion"].strip()))
            db.session.commit()
            flash("Vacuna agregada.", "success")
            return redirect(url_for("admin.vacunas"))
    return render_template("admin/vacuna_form.html", vacuna=None)


@bp.route("/vacunas/<int:id>/editar", methods=["GET", "POST"])
@admin_required
def vacuna_editar(id):
    vacuna = db.get_or_404(Vacuna, id)
    if request.method == "POST":
        vacuna.nombre = request.form["nombre"].strip()
        vacuna.descripcion = request.form["descripcion"].strip()
        db.session.commit()
        flash("Vacuna actualizada.", "success")
        return redirect(url_for("admin.vacunas"))
    return render_template("admin/vacuna_form.html", vacuna=vacuna)


@bp.route("/vacunas/<int:id>/eliminar", methods=["POST"])
@admin_required
def vacuna_eliminar(id):
    vacuna = db.get_or_404(Vacuna, id)
    from .models import MascotaVacuna
    if MascotaVacuna.query.filter_by(vacuna_id=id).first():
        flash("No se puede eliminar: hay mascotas con esta vacuna.", "warning")
    else:
        db.session.delete(vacuna)
        db.session.commit()
        flash("Vacuna eliminada.", "success")
    return redirect(url_for("admin.vacunas"))
