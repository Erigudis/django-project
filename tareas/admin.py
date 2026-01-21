from django.contrib import admin
from .models import Tarea

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estado', 'fecha_creacion')  # Cambia 'completada' por 'estado'
    list_filter = ('estado', 'fecha_creacion')  # Cambia 'completada' por 'estado'
    search_fields = ('titulo', 'descripcion')
    ordering = ('-fecha_creacion',)