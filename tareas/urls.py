from django.urls import path
from . import views

urlpatterns = [
    # Lista de tareas (página principal)
    path('', views.lista_tareas, name='lista_tareas'),
    
    # Crear nueva tarea
    path('nueva/', views.crear_tarea, name='crear_tarea'),
    
    # Editar tarea existente
    path('editar/<int:pk>/', views.editar_tarea, name='editar_tarea'),
    
    # Cambiar estado de tarea
    path('cambiar-estado/<int:pk>/', views.cambiar_estado, name='cambiar_estado'),
    
    # Eliminar tarea
    path('eliminar/<int:pk>/', views.EliminarTarea.as_view(), name='eliminar_tarea'),
]