import re
from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'correo']

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')

        # Verifica que solo tenga letras y espacios
        if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúñÑ\s]+$', nombre):
            raise forms.ValidationError("El nombre solo puede contener letras y espacios, sin números ni caracteres especiales.")

        return nombre

    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad < 5:
            raise forms.ValidationError("La edad debe ser mayor o igual a 5 años.")
        return edad
