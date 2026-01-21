from django.db import models

class Tarea(models.Model):
    # Opciones para el campo 'estado' (exactamente como pide el PDF)
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en_progreso', 'En Progreso'),
        ('completada', 'Completada'),
    ]
    
    # Campos del modelo (como pide el PDF)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)  # Texto largo, opcional
    estado = models.CharField(
        max_length=20, 
        choices=ESTADOS, 
        default='pendiente'  # Por defecto "pendiente"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)  # Automática
    
    def __str__(self):
        return f"{self.titulo} ({self.get_estado_display()})"
    
    # Método útil para la interfaz
    def marcar_completada(self):
        self.estado = 'completada'
        self.save()