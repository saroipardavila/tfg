from pathlib import Path

# Build paths inside the project like this: BASE_DIR / "subdir".
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "django-insecure-p-*8rcet4s08f!anz2n@c1r!ks49k6&n9u7l310kj8sc%_3ja)"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

# Application definition

INSTALLED_APPS = [
    "app",
]

ROOT_URLCONF = "tfg.urls"

WSGI_APPLICATION = "tfg.wsgi.application"
