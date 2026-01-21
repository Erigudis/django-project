from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic.edit import DeleteView
from .models import Tarea
from .forms import TareaForm

# 1. LISTAR tareas
def lista_tareas(request):
    tareas = Tarea.objects.all().order_by('-fecha_creacion')
    return render(request, 'tareas/lista.html', {'tareas': tareas})

# 2. CREAR tarea
def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    
    return render(request, 'tareas/formulario.html', {
        'form': form,
        'titulo_form': 'Crear Nueva Tarea',
        'boton_texto': 'Crear Tarea'
    })

# 3. EDITAR tarea
def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    
    return render(request, 'tareas/formulario.html', {
        'form': form,
        'titulo_form': f'Editar Tarea: {tarea.titulo}',
        'boton_texto': 'Guardar Cambios'
    })

# 4. CAMBIAR ESTADO (nueva funcionalidad)
def cambiar_estado(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    
    if request.method == 'POST':
        nuevo_estado = request.POST.get('nuevo_estado')
        if nuevo_estado in ['pendiente', 'en_progreso', 'completada']:
            tarea.estado = nuevo_estado
            tarea.save()
    
    return redirect('lista_tareas')

# 5. ELIMINAR tarea (con DeleteView)
class EliminarTarea(DeleteView):
    model = Tarea
    template_name = 'tareas/confirmar_eliminar.html'
    success_url = reverse_lazy('lista_tareas')
    context_object_name = 'tarea'