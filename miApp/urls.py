# Archivo: miApp/urls.py

from django.urls import path
from . import views # Importamos el archivo views.py (que aún no creamos)

# 'app_name' ayuda a organizar las URLs, lo usaremos en el HTML
app_name = 'miApp'

urlpatterns = [
    # 1. Página Principal (Visualización de salas - Req. 2)
    # URL: /
    # Vista: views.lista_salas
    # Nombre: 'lista_salas' (para usar en el HTML)
    path('', views.lista_salas, name='lista_salas'),

    # 2. Detalle de Sala (Req. 3)
    # URL: /sala/1/, /sala/2/, etc.
    # <int:sala_id> es un parámetro dinámico. Django pasará el '1'
    # como un argumento llamado 'sala_id' a la vista.
    path('sala/<int:sala_id>/', views.detalle_sala, name='detalle_sala'),

    # 3. Formulario de Reserva (Req. 2)
    # URL: /sala/1/reservar/
    path('sala/<int:sala_id>/reservar/', views.reservar_sala, name='reservar_sala'),
]