from flask import Blueprint, render_template, request, redirect, url_for, flash, abort, Response
from flask_login import login_required
from .extensions import db
from .models import Mascota, Especie, Vacuna, MascotaVacuna
from .utils import admin_required

bp = Blueprint("mascotas", __name__)

EXTENSIONES = {"jpg", "jpeg", "png", "webp"}


def leer_foto(archivo):
    """Lee la foto subida y devuelve (bytes, tipo). La foto se guarda en la base de datos."""
    if not archivo or archivo.filename == "":
        return None, None
    extension = archivo.filename.rsplit(".", 1)[-1].lower()
    if extension not in EXTENSIONES:
        return None, None
    tipos = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}
    return archivo.read(), tipos[extension]


def actualizar_vacunas(mascota, ids_marcados):
    """Deja en la mascota solo las vacunas marcadas en el formulario."""
    ids_marcados = {int(i) for i in ids_marcados}
    for mv in list(mascota.vacunas_aplicadas):
        if mv.vacuna_id not in ids_marcados:
            db.session.delete(mv)
    ya_tiene = {mv.vacuna_id for mv in mascota.vacunas_aplicadas}
    for vacuna_id in ids_marcados - ya_tiene:
        mascota.vacunas_aplicadas.append(MascotaVacuna(vacuna_id=vacuna_id))


# ---------- Vista del adoptante ----------
@bp.route("/")
@login_required
def catalogo():
    especie_id = request.args.get("especie", type=int)
    consulta = Mascota.query.filter_by(estado="Disponible")
    if especie_id:
        consulta = consulta.filter_by(especie_id=especie_id)
    return render_template(
        "mascotas/catalogo.html",
        mascotas=consulta.order_by(Mascota.nombre).all(),
        especies=Especie.query.all(),
        especie_id=especie_id,
    )


@bp.route("/<int:id>/foto")
@login_required
def foto(id):
    mascota = db.get_or_404(Mascota, id)
    if not mascota.foto_mime:
        abort(404)
    respuesta = Response(mascota.foto_data, mimetype=mascota.foto_mime)
    respuesta.headers["Cache-Control"] = "private, max-age=60"
    return respuesta


@bp.route("/<int:id>")
@login_required
def detalle(id):
    mascota = db.get_or_404(Mascota, id)
    return render_template("mascotas/detalle.html", mascota=mascota)


# ---------- CRUD del administrador ----------
@bp.route("/admin")
@admin_required
def lista_admin():
    estado = request.args.get("estado", "")
    especie_id = request.args.get("especie", type=int)
    consulta = Mascota.query
    if estado:
        consulta = consulta.filter_by(estado=estado)
    if especie_id:
        consulta = consulta.filter_by(especie_id=especie_id)
    return render_template(
        "mascotas/admin_lista.html",
        mascotas=consulta.order_by(Mascota.id.desc()).all(),
        especies=Especie.query.all(),
        estado=estado,
        especie_id=especie_id,
    )


@bp.route("/nueva", methods=["GET", "POST"])
@admin_required
def nueva():
    if request.method == "POST":
        foto_data, foto_mime = leer_foto(request.files.get("foto"))
        if Mascota.query.filter_by(codigo=request.form["codigo"].strip()).first():
            flash("Ya existe una mascota con ese código.", "danger")
        else:
            mascota = Mascota(
                especie_id=int(request.form["especie_id"]),
                codigo=request.form["codigo"].strip(),
                nombre=request.form["nombre"].strip(),
                sexo=request.form["sexo"],
                edad=request.form["edad"].strip(),
                descripcion=request.form["descripcion"].strip(),
                esta_esterilizado="esta_esterilizado" in request.form,
                foto_data=foto_data,
                foto_mime=foto_mime,
            )
            db.session.add(mascota)
            actualizar_vacunas(mascota, request.form.getlist("vacunas"))
            db.session.commit()
            flash("Mascota publicada.", "success")
            return redirect(url_for("mascotas.lista_admin"))
    return render_template(
        "mascotas/form.html",
        mascota=None,
        especies=Especie.query.all(),
        vacunas=Vacuna.query.order_by(Vacuna.nombre).all(),
        marcadas=set(),
        sugerido=f"REF-{Mascota.query.count() + 1:03d}",
    )


@bp.route("/<int:id>/editar", methods=["GET", "POST"])
@admin_required
def editar(id):
    mascota = db.get_or_404(Mascota, id)
    if request.method == "POST":
        mascota.especie_id = int(request.form["especie_id"])
        mascota.nombre = request.form["nombre"].strip()
        mascota.sexo = request.form["sexo"]
        mascota.edad = request.form["edad"].strip()
        mascota.descripcion = request.form["descripcion"].strip()
        mascota.esta_esterilizado = "esta_esterilizado" in request.form
        mascota.estado = request.form["estado"]
        foto_data, foto_mime = leer_foto(request.files.get("foto"))
        if foto_data:
            mascota.foto_data = foto_data
            mascota.foto_mime = foto_mime
        actualizar_vacunas(mascota, request.form.getlist("vacunas"))
        db.session.commit()
        flash("Mascota actualizada.", "success")
        return redirect(url_for("mascotas.lista_admin"))
    return render_template(
        "mascotas/form.html",
        mascota=mascota,
        especies=Especie.query.all(),
        vacunas=Vacuna.query.order_by(Vacuna.nombre).all(),
        marcadas={mv.vacuna_id for mv in mascota.vacunas_aplicadas},
        sugerido=mascota.codigo,
    )


@bp.route("/<int:id>/eliminar", methods=["POST"])
@admin_required
def eliminar(id):
    mascota = db.get_or_404(Mascota, id)
    if mascota.adopciones:
        flash("No se puede eliminar: la mascota tiene trámites de adopción.", "warning")
    else:
        db.session.delete(mascota)
        db.session.commit()
        flash("Mascota eliminada.", "success")
    return redirect(url_for("mascotas.lista_admin"))
