# Archivo: miApp/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Sala, Reserva
from .forms import ReservaForm
from django.contrib import messages

# --- Función de utilidad (Req. 4) ---
def actualizar_disponibilidad_salas():
    # ... (aquí va el resto de la función)
    reservas_expiradas = Reserva.objects.filter(
        sala__disponible=False, 
        fecha_hora_termino__lte=timezone.now()
    )
    for reserva in reservas_expiradas:
        sala = reserva.sala
        sala.disponible = True
        sala.save()


# --- Vista 1: Página Principal (Lista de Salas - Req. 2) ---
#
# ASEGÚRATE DE QUE ESTA FUNCIÓN EXISTA Y SE LLAME ASÍ
#
def lista_salas(request):

    # 1. Ejecutamos la función de limpieza
    actualizar_disponibilidad_salas()

    # 2. Obtenemos las salas
    salas = Sala.objects.filter(habilitada=True)

    # 3. Creamos el contexto
    context = {
        'salas': salas,
    }

    # 4. Renderizamos la plantilla
    return render(request, 'miApp/lista_salas.html', context)


# --- Vista 2: Detalle de Sala (Req. 3) ---
def detalle_sala(request, sala_id):
    # ... (aquí va el resto de la función)
    actualizar_disponibilidad_salas()
    sala = get_object_or_404(Sala, id=sala_id)
    reserva_activa = None
    if not sala.disponible:
        reserva_activa = Reserva.objects.filter(
            sala=sala,
            fecha_hora_termino__gt=timezone.now()
        ).first() 
    context = {
        'sala': sala,
        'reserva_activa': reserva_activa,
    }
    return render(request, 'miApp/detalle_sala.html', context)


# --- Vista 3: Reservar Sala (Formulario - Req. 2) ---
def reservar_sala(request, sala_id):
    # ... (aquí va el resto de la función)
    sala = get_object_or_404(Sala, id=sala_id)

    if not sala.disponible or not sala.habilitada:
        messages.error(request, 'Esta sala no está disponible para reservar.')
        return redirect('miApp:detalle_sala', sala_id=sala.id)

    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.sala = sala
            reserva.save() 
            sala.disponible = False
            sala.save()
            messages.success(request, f'¡Sala {sala.nombre} reservada exitosamente!')
            return redirect('miApp:detalle_sala', sala_id=sala.id)
    else:
        form = ReservaForm()

    context = {
        'form': form,
        'sala': sala,
    }
    return render(request, 'miApp/reservar_sala.html', context)