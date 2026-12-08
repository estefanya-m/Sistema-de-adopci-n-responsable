"""Datos iniciales: roles, especies, vacunas y un administrador."""
from app import create_app
from app.extensions import db
from app.models import Rol, Usuario, Especie, Vacuna

app = create_app()

with app.app_context():
    if Rol.query.first():
        print("La base ya tiene datos. Nada que hacer.")
        raise SystemExit

    admin_rol = Rol(nombre="Admin", descripcion="Administrador del refugio")
    adoptante_rol = Rol(nombre="Adoptante", descripcion="Persona que desea adoptar")
    db.session.add_all([admin_rol, adoptante_rol])
    db.session.add_all([Especie(nombre="Perro"), Especie(nombre="Gato")])
    db.session.add_all([
        Vacuna(nombre="Antirrábica", descripcion="Previene la rabia"),
        Vacuna(nombre="Triple Felina", descripcion="Para gatos"),
        Vacuna(nombre="Hexavalente", descripcion="Para perros"),
        Vacuna(nombre="Desparasitación", descripcion="Control de parásitos"),
    ])
    db.session.flush()

    admin = Usuario(
        rol_id=admin_rol.id,
        nombre_completo="Administrador del Refugio",
        ci="0000000",
        email="admin@adopcion.bo",
    )
    admin.set_password("Admin2026")
    db.session.add(admin)
    db.session.commit()
    print("Datos iniciales creados. Admin: admin@adopcion.bo / Admin2026")
