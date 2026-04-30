"""
Configuración mínima de Django utilizada únicamente con fines demostrativos
en el contexto del TFG. Se han omitido ajustes avanzados de producción.
"""

SECRET_KEY = "asdf"

DEBUG = True

INSTALLED_APPS = [
    "app",
]

ROOT_URLCONF = "tfg.urls"
