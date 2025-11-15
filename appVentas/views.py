from django.shortcuts import render,redirect,get_object_or_404
from .models import Cliente,Tienda,Compra
from .forms import ClienteForm,TiendaForm,CompraForm
import datetime

from django.shortcuts import render

# Create your views here.
def listar_clientes(request):
    clientes= Cliente.objects.all() #SELECT*FROMCLIENTES
    return render(request,'listar_clientes.html',{'clientes':clientes})

def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            Cliente.objects.create(
               nombre = form.cleaned_data['nombre'],
               email = form.cleaned_data['correo'] 
            )
            return redirect('lista_clientes')
    else:
        form = ClienteForm()
        return render(request, 'nuevo_cliente.html',{'form': form})

def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente = id)
    cliente.delete()
    return redirect('lista_clientes')

def actualizar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente = id)
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente.nombre = form.cleaned_data['nombre']
            cliente.email = form.cleaned_data['correo']
            cliente.save()
            return redirect('lista_clientes')
    else:
        form = ClienteForm(initial={
            'nombre': cliente.nombre,
            'correo': cliente.email,
        })
        return render(request, 'actualizar_cliente.html', {'form':form})

#TIENDAS
def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return render(request, 'listar_tiendas.html', {'tiendas': tiendas})

def crear_tienda(request):
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            Tienda.objects.create(
               nombre = form.cleaned_data['nombre'],
               direccion = form.cleaned_data['direccion'] 
            )
            return redirect('lista_tiendas')
    else:
        form = TiendaForm()
        return render(request, 'nueva_tienda.html',{'form': form})


def eliminar_tienda(request, id):
    tienda = get_object_or_404(Cliente, pk = id)
    tienda.delete()
    return redirect('lista_tiendas')

def actualizar_tienda(request, id):
    tienda = get_object_or_404(Cliente, id_cliente = id)
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            tienda.nombre = form.cleaned_data['nombre']
            tienda.direccion = form.cleaned_data['direccion']
            tienda.save()
            return redirect('lista_tiendas')
    else:
        form = TiendaForm(initial={
            'nombre': tienda.nombre,
            'correo': tienda.email,
        })
        return render(request, 'actualizar_tienda.html', {'form':form})

#COMPRAS

def listar_compras(request):
    compras = Compra.objects.all()
    return render(request, 'listar_compras.html', {'compras': compras})

def crear_compra(request):
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            Compra.objects.create(
                fecha=datetime.date.today(),
                monto = form.cleaned_data['monto'],
                cliente = form.cleaned_data['cliente'],
                tienda = form.cleaned_data['tienda']  
            )
            return redirect('lista_compras')
    else:
        form = CompraForm()
        return render(request, 'nueva_compra.html',{'form': form})


def eliminar_compra(request, id):
    compra = get_object_or_404(Compra, pk = id)
    compra.delete()
    return redirect('lista_compras')

def actualizar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra = id)
    if request.method == 'POST':
        form = CompraForm(request.POST,instance=compra)
        if form.is_valid():
            compra.fecha = datetime.date.today()  
            compra.monto = form.cleaned_data['monto']
            compra.cliente = form.cleaned_data['cliente']
            compra.tienda = form.cleaned_data['tienda']
            compra.save()
            return redirect('lista_compras')
    else:
        form = CompraForm(initial={
            'monto': compra.monto,
            'cliente': compra.cliente,
            'tienda': compra.tienda})
    return render(request, 'actualizar_compra.html', {'form':form})




def principal(request):
    return render(request, 'principal.html')