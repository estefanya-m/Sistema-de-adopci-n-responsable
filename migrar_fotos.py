"""Pasa las fotos que están como archivos (app/static/uploads) a la base de datos.
Uso (con el entorno virtual activado):  python migrar_fotos.py"""
import os
from app import create_app
from app.extensions import db
from app.models import Mascota

TIPOS = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}
app = create_app()

with app.app_context():
    for m in Mascota.query.all():
        if m.foto_url and not m.foto_mime:
            ruta = os.path.join(app.config["UPLOAD_FOLDER"], m.foto_url)
            ext = m.foto_url.rsplit(".", 1)[-1].lower()
            if os.path.exists(ruta) and ext in TIPOS:
                with open(ruta, "rb") as f:
                    m.foto_data = f.read()
                m.foto_mime = TIPOS[ext]
                print("Foto pasada a la base de datos:", m.nombre)
            else:
                print("No se encontró el archivo de:", m.nombre)
    db.session.commit()
print("Listo.")
