from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from .extensions import db
from .models import Usuario, Rol

bp = Blueprint("auth", __name__)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        usuario = Usuario.query.filter_by(email=email).first()

        if usuario is None or not usuario.check_password(request.form["password"]):
            flash("Correo o contraseña incorrectos.", "danger")
        elif not usuario.activo:
            flash("Tu cuenta está suspendida. Comunícate con el refugio.", "warning")
        else:
            login_user(usuario)
            return redirect(url_for("main.inicio"))
    return render_template("auth/login.html")


@bp.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        ci = request.form["ci"].strip()

        if Usuario.query.filter_by(email=email).first():
            flash("Ese correo ya está registrado.", "danger")
        elif Usuario.query.filter_by(ci=ci).first():
            flash("Ese CI ya está registrado.", "danger")
        elif len(request.form["password"]) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "danger")
        else:
            rol = Rol.query.filter_by(nombre="Adoptante").first()
            usuario = Usuario(
                rol_id=rol.id,
                nombre_completo=request.form["nombre_completo"].strip(),
                ci=ci,
                email=email,
                telefono=request.form.get("telefono", "").strip(),
                direccion=request.form.get("direccion", "").strip(),
            )
            usuario.set_password(request.form["password"])
            db.session.add(usuario)
            db.session.commit()
            flash("Cuenta creada. Ya puedes iniciar sesión.", "success")
            return redirect(url_for("auth.login"))
    return render_template("auth/registro.html")


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
