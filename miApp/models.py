# Archivo: miApp/models.py

from django.db import models
from django.utils import timezone
import datetime

# --- Modelo Sala ---
class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    disponible = models.BooleanField(default=True)
    habilitada = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

# --- Modelo Reserva ---
class Reserva(models.Model):
    rut = models.CharField(max_length=12)
    fecha_hora_inicio = models.DateTimeField(default=timezone.now)
    fecha_hora_termino = models.DateTimeField(null=True, blank=True)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)

    def __str__(self):
        fecha_str = self.fecha_hora_inicio.strftime("%d-%m-%Y %H:%M")
        return f"Reserva de {self.sala.nombre} por {self.rut} el {fecha_str}"

    def save(self, *args, **kwargs):
        if not self.fecha_hora_termino:
            self.fecha_hora_termino = self.fecha_hora_inicio + datetime.timedelta(hours=2)
        super().save(*args, **kwargs)