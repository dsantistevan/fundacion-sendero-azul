from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import beneficiario
from .forms import BeneficiarioForm
# Create your views here.

def inicio(request):
    return render(request, 'paginas/inicio.html')
def nosotros(request):
    return render(request, 'paginas/nosotros.html')

def beneficiarios(request):
    beneficiarios = beneficiario.objects.all()
    return render(request, 'beneficiarios/index.html', {'beneficiarios': beneficiarios})

def crear(request):
    formulario = BeneficiarioForm(request.POST or None, request.FILES or None)
    if formulario.is_valid():
        formulario.save()
        return redirect('beneficiarios')
    return render(request, 'beneficiarios/crear.html', {'formulario': formulario})

def editar(request, id):
    beneficiarios = beneficiario.objects.get(id=id)
    formulario = BeneficiarioForm(request.POST or None, request.FILES or None, instance=beneficiarios)
    if formulario.is_valid() and request.POST:
        formulario.save()
        return redirect('beneficiarios')
    return render(request, 'beneficiarios/editar.html', {'formulario': formulario})
def eliminar(request, id):
    beneficiarios = beneficiario.objects.get(id=id)
    beneficiarios.delete()
    return redirect('beneficiarios')


