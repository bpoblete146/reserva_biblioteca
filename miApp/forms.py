from django import forms
from .models import Reserva

# --- Función para validar RUT ---
def validar_rut(rut):
    # Normalizar
    rut = rut.upper().replace(".", "").replace("-", "")
    
    if len(rut) < 8:
        raise forms.ValidationError("El RUT es demasiado corto.")

    cuerpo = rut[:-1]
    dv = rut[-1]

    if not cuerpo.isdigit():
        raise forms.ValidationError("El cuerpo del RUT debe contener solo números.")

    # --- Calcular DV válido ---
    suma = 0
    multiplo = 2
    for c in reversed(cuerpo):
        suma += int(c) * multiplo
        multiplo = 2 if multiplo == 7 else multiplo + 1

    dv_calc = 11 - (suma % 11)
    
    if dv_calc == 11:
        dv_calc = "0"
    elif dv_calc == 10:
        dv_calc = "K"
    else:
        dv_calc = str(dv_calc)

    # Comparar DV ingresado vs calculado
    if dv != dv_calc:
        raise forms.ValidationError("El RUT no es válido.")

    return f"{cuerpo}-{dv}"  # Formato limpio


# --- Formulario de Reserva ---
class ReservaForm(forms.ModelForm):

    def clean_rut(self):
        rut = self.cleaned_data['rut']
        return validar_rut(rut)

    class Meta:
        model = Reserva
        
        fields = ['rut']

        labels = {
            'rut': 'RUT (sin puntos y con guion)',
        }

        widgets = {
            'rut': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ej: 12345678-9'
                }
            ),
        }
