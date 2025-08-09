from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['titulo', 'descripcion', 'importante']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Escribe reparacion o instalacion'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Realize una descripcion del servicio'}),
            'importante': forms.CheckboxInput(attrs={'class': 'form-check-input m-auto'}),
        }