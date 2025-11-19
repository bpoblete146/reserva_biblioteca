# Archivo: miProyecto/urls.py

from django.contrib import admin
from django.urls import path, include # <-- ¡Importa 'include'!

urlpatterns = [
    path('admin/', admin.site.urls),
    # Esta línea le dice a Django:
    # "Cualquier URL que empiece con la raíz (''),
    # envíala al archivo de URLs de 'miApp'".
    path('', include('miApp.urls')), 
   
]
