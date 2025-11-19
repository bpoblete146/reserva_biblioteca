# Archivo: miApp/admin.py

from django.contrib import admin
from .models import Sala, Reserva # Importamos los modelos que creamos

# --- Personalización del Admin para Sala ---
# Queremos ver más información en la lista de salas del admin
class SalaAdmin(admin.ModelAdmin):
    # Define qué columnas se mostrarán en la lista
    list_display = ('nombre', 'capacidad', 'disponible', 'habilitada')
    # Agrega filtros en el panel derecho
    list_filter = ('disponible', 'habilitada')
    # Agrega una barra de búsqueda
    search_fields = ('nombre',)

# --- Personalización del Admin para Reserva ---
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('sala', 'rut', 'fecha_hora_inicio', 'fecha_hora_termino')
    list_filter = ('sala', 'fecha_hora_inicio')
    search_fields = ('rut', 'sala__nombre')

# Registramos los modelos en el sitio de administración.
# Ahora Django mostrará una interfaz automática para "Crear, Editar, Eliminar y Ver"
# estos modelos.
admin.site.register(Sala, SalaAdmin)
admin.site.register(Reserva, ReservaAdmin)