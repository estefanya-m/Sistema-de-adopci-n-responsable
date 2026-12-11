from datetime import datetime, date, timezone
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extensions import db


def ahora():
    return datetime.now(timezone.utc)


class Rol(db.Model):
    __tablename__ = "roles"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(30), nullable=False, unique=True)
    descripcion = db.Column(db.String(120))
    usuarios = db.relationship("Usuario", back_populates="rol")


class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    rol_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)
    nombre_completo = db.Column(db.String(120), nullable=False)
    ci = db.Column(db.String(20), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    telefono = db.Column(db.String(20))
    direccion = db.Column(db.Text)
    activo = db.Column(db.Boolean, nullable=False, default=True)  # False = bloqueado
    fecha_registro = db.Column(db.DateTime, default=ahora)

    rol = db.relationship("Rol", back_populates="usuarios")
    adopciones = db.relationship("Adopcion", back_populates="usuario")

    def set_password(self, plano):
        self.password_hash = generate_password_hash(plano)

    def check_password(self, plano):
        return check_password_hash(self.password_hash, plano)

    @property
    def es_admin(self):
        return self.rol.nombre == "Admin"


class Especie(db.Model):
    __tablename__ = "especies"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(30), nullable=False, unique=True)
    mascotas = db.relationship("Mascota", back_populates="especie")


class Mascota(db.Model):
    __tablename__ = "mascotas"
    id = db.Column(db.Integer, primary_key=True)
    especie_id = db.Column(db.Integer, db.ForeignKey("especies.id"), nullable=False)
    codigo = db.Column(db.String(20), nullable=False, unique=True)
    nombre = db.Column(db.String(60), nullable=False)
    sexo = db.Column(db.String(10), nullable=False)
    edad = db.Column(db.String(30))
    descripcion = db.Column(db.Text)
    foto_url = db.Column(db.String(200))  # fotos antiguas (archivo)
    foto_data = db.deferred(db.Column(db.LargeBinary))  # foto guardada en la base de datos
    foto_mime = db.Column(db.String(30))
    esta_esterilizado = db.Column(db.Boolean, nullable=False, default=False)
    # Disponible, En espera, En seguimiento, Adoptado
    estado = db.Column(db.String(20), nullable=False, default="Disponible")

    especie = db.relationship("Especie", back_populates="mascotas")
    vacunas_aplicadas = db.relationship(
        "MascotaVacuna", back_populates="mascota", cascade="all, delete-orphan"
    )
    adopciones = db.relationship("Adopcion", back_populates="mascota")

    def vacunas_faltantes(self):
        tiene = {mv.vacuna_id for mv in self.vacunas_aplicadas}
        return [v for v in Vacuna.query.order_by(Vacuna.nombre).all() if v.id not in tiene]


class Vacuna(db.Model):
    __tablename__ = "vacunas"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(60), nullable=False, unique=True)
    descripcion = db.Column(db.String(150))


class MascotaVacuna(db.Model):
    __tablename__ = "mascota_vacunas"
    id = db.Column(db.Integer, primary_key=True)
    mascota_id = db.Column(db.Integer, db.ForeignKey("mascotas.id"), nullable=False)
    vacuna_id = db.Column(db.Integer, db.ForeignKey("vacunas.id"), nullable=False)
    fecha_aplicacion = db.Column(db.Date, default=date.today)

    mascota = db.relationship("Mascota", back_populates="vacunas_aplicadas")
    vacuna = db.relationship("Vacuna")


class Adopcion(db.Model):
    __tablename__ = "adopciones"
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    mascota_id = db.Column(db.Integer, db.ForeignKey("mascotas.id"), nullable=False)
    motivo = db.Column(db.Text, nullable=False)
    compromiso_cuidado = db.Column(db.Boolean, nullable=False, default=False)
    compromiso_esterilizacion = db.Column(db.Boolean, nullable=False, default=False)
    fecha_solicitud = db.Column(db.DateTime, default=ahora)
    # En espera, Aprobada, Completada, Cancelada, Rechazada
    estado = db.Column(db.String(20), nullable=False, default="En espera")

    usuario = db.relationship("Usuario", back_populates="adopciones")
    mascota = db.relationship("Mascota", back_populates="adopciones")
    seguimientos = db.relationship(
        "Seguimiento",
        back_populates="adopcion",
        cascade="all, delete-orphan",
        order_by="Seguimiento.mes_numero",
    )

    @property
    def controles_aprobados(self):
        return sum(1 for s in self.seguimientos if s.aprobado)


class Seguimiento(db.Model):
    __tablename__ = "seguimientos"
    id = db.Column(db.Integer, primary_key=True)
    adopcion_id = db.Column(db.Integer, db.ForeignKey("adopciones.id"), nullable=False)
    mes_numero = db.Column(db.Integer, nullable=False)  # 1, 2, 3
    fecha_programada = db.Column(db.Date)
    fecha_revision = db.Column(db.Date)
    observaciones = db.Column(db.Text)
    aprobado = db.Column(db.Boolean, nullable=False, default=False)

    adopcion = db.relationship("Adopcion", back_populates="seguimientos")
