# Archivo: miApp/forms.py

from django import forms
from .models import Reserva

# Creamos un formulario basado en el Modelo "Reserva"
class ReservaForm(forms.ModelForm):

    # 'Meta' es una clase interna que le da instrucciones al formulario
    class Meta:
        # Le decimos que el modelo base es "Reserva"
        model = Reserva

        # Le decimos qué campos del modelo debe mostrar en el formulario.
        # Solo necesitamos el RUT.
        fields = ['rut']

        # (Opcional) Podemos ponerle etiquetas más bonitas
        labels = {
            'rut': 'RUT (sin puntos y con guion)',
        }

        # (Opcional) Podemos agregarle clases de CSS
        widgets = {
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 12345678-9'}),
        }