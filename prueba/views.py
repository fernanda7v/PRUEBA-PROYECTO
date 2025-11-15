from django.shortcuts import render,HttpResponse
#from django.urls import reverse
from datetime import datetime
from .forms import  ClienteForm

# Create your views here.
def saludo(request):
    return HttpResponse("Hola les saluda Django")
def info_usuario(request):
    nombre="Jeon Jungkook"
    edad=27
    return HttpResponse(f"Hola soy {nombre} y mi edad es {edad}")

def saludo_mejorado(request,nombre,edad):
    return HttpResponse(f"Hola soy {nombre} y mi edad es {edad}")
def tabla_multiplicacion(request):
    num=5
    resultado=""
    for i in range(1,11):
        resultado+=f"{num}x{i}={num*i}<br>"
    return HttpResponse(resultado)
def saludo2(request):
    datos ={
        'nombre':'Jeon Jungkook',
        'edad':27
    }
    return render(request, 'saludo.html', datos)
def info(request):
    return render(request, 'informacion.html')

def nuevo_saludo(request,nombre,edad):
    return render(request,'nuevo_saludo.html',{'nombre':nombre,'edad':edad })
def tabla_producto(request,num):
    lista=[]
    for i in range(1,11):
        res= f"{num} * {i} = {num * i}"
        lista.append(res)
    return render(request,'tabla_multiplicar.html',{'lista':lista,'num':num})

def formulario_cliente(request):
    datos=None
    if request.method =='POST':
        nombre=request.POST.get('nombre')
        correo=request.POST.get('correo')
        anioNac=request.POST.get('anioNac')
        edad=datetime.now().year-int(anioNac)
        datos={
            'nombre':nombre,
            'correo':correo,
            'anioNac':anioNac,
            'edad':edad,

        }
    return render(request,'formulario.html',{'datos':datos})
def crear_cliente(request):
    datos=None
    if request.method =='POST':
    
        form=ClienteForm(request.POST)#creando un objeto de la clase clienteform
        if form.is_valid():
            datos=form.cleaned_data
            return render(request,'cliente_exito.html',{'datos':datos})
    else:
        inicial={
            'nombre':'',
            'correo':'',
            'anioNac':'',
        }
        form=ClienteForm(initial=inicial)
    return render(request, 'cliente_formulario.html',{'form':form},{'datos':datos})
