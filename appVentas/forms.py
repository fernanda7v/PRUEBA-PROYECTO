from django import forms
from .models import Cliente, Tienda
class ClienteForm(forms.Form):
    nombre = forms.CharField(label="Nombre", required=True)
    correo = forms.EmailField(label="Correo", required=True)


class TiendaForm(forms.Form):
    nombre = forms.CharField(label="Nombre", required=True)
    direccion = forms.CharField(label="Nombre", required=True)

class CompraForm(forms.Form):
    monto = forms.DecimalField(label="Monto",  max_digits=10, decimal_places=2, required=True)
    cliente = forms.ModelChoiceField(label="Cliente",queryset=Cliente.objects.all(),required=True)
    tienda = forms.ModelChoiceField(label="Tienda",queryset=Tienda.objects.all(),required=True )