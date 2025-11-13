from django.http import HttpResponse
from django.conf import settings
from django.urls import path
from django.core.wsgi import get_wsgi_application

# === Minimal Django settings ===
settings.configure(
    DEBUG=True,
    ROOT_URLCONF=__name__,   # This file is the URL config
    ALLOWED_HOSTS=['*'],
)

# === The only view ===
def hello(request):
    return HttpResponse("<h1>Hello World from Django!</h1>")

# === URL routing ===
urlpatterns = [
    path('', hello),
]

# === WSGI app ===
application = get_wsgi_application()