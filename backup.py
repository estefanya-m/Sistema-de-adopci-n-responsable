"""Copia de seguridad de la base de datos con pg_dump.
Uso:  python backup.py
Requiere que pg_dump esté en el PATH (viene con PostgreSQL)."""
import os
import subprocess
from datetime import datetime
from sqlalchemy.engine import make_url
from config import Config, BASE_DIR

url = make_url(Config.SQLALCHEMY_DATABASE_URI)
carpeta = os.path.join(BASE_DIR, "backups")
os.makedirs(carpeta, exist_ok=True)
archivo = os.path.join(carpeta, f"{url.database}_{datetime.now():%Y%m%d_%H%M%S}.sql")

entorno = dict(os.environ, PGPASSWORD=url.password or "")
subprocess.run(
    ["pg_dump", "-h", url.host or "localhost", "-p", str(url.port or 5432),
     "-U", url.username, "-f", archivo, url.database],
    check=True, env=entorno,
)
print("Backup creado:", archivo)
