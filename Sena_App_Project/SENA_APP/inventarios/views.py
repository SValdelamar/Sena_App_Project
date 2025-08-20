from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import InventarioAula
from django.views import generic




# Create your views here.
def inventarios(request):
    lista_inventarios = InventarioAula.objects.all().order_by('nombre_elemento', 'ubicacion')
    template = loader.get_template('lista_inventarios.html')
    context = {
    'lista_inventarios': lista_inventarios,
    'total_inventarios': lista_inventarios.count(),
    }
    return HttpResponse(template.render(context, request))

# inventarios/views.py
from django.shortcuts import render, redirect

def agregar_inventario(request):
    if request.method == 'POST':
        form = InventarioAula(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inventarios:lista_inventarios.html') # Redirige a la lista
    else:
        form = InventarioAula()
    return render(request, 'agregar_inventario.html', {'form': form})

class InventarioAulaForm(generic.FormView):
    template = loader.get_template('agregar_inventario.html')
    from_class = InventarioAula
    success_url = '../agregar/'
    
    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

