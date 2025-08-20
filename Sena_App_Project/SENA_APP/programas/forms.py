from django import forms
from .models import Programa

class ProgramasForm(forms.Form):
    codigo = forms.CharField(max_length=20, label= "codigo", help_text="Código del Programa")
    nombre = forms.CharField(max_length=200, label= "nombre" ,help_text="Nombre del Programa")
    nivel_formacion = forms.ChoiceField(choices=Programa.NIVEL_FORMACION_CHOICES, label="Nivel de Formación")
    modalidad = forms.ChoiceField(label="modalidad", choices=Programa.MODALIDAD_CHOICES,)
    duracion_meses = forms.DateField(label="duracion_meses",help_text="Duración en Meses")
    duracion_horas = forms.DateField(label="duracion_horas",help_text="Duración en Horas")
    descripcion = forms.CharField(help_text="Descripción del Programa")
    competencias = forms.CharField(help_text="Competencias a Desarrollar")
    perfil_egreso = forms.CharField(max_length=1000, label="perfil_egreso", help_text="Perfil de Egreso")
    requisitos_ingreso = forms.CharField(max_length=1000, label="requisitos_ingreso", help_text="Requisitos de Ingreso")
    centro_formacion = forms.CharField(max_length=200, help_text="Centro de Formación")
    regional = forms.CharField(max_length=100, label="regional", help_text="Regional")
    estado = forms.ChoiceField(choices=Programa.ESTADO_CHOICES,label="Estado")
    fecha_creacion = forms.DateField(label="fecha_creacion",help_text="Fecha de Creación del Programa")
    fecha_registro = forms.DateField(label="fecha_registro",help_text="Fecha de Registro")
    
    def clean(self):
        cleaned_data = super().clean()
        codigo = cleaned_data.get('codigo')
        nombre = cleaned_data.get('nombre')
        nivel_formacion = cleaned_data.get('nivel_formacion')
        modalidad = cleaned_data.get('modalidad')

        if not codigo or not nombre or not nivel_formacion or not modalidad:
            raise forms.ValidationError("Todos los campos son obligatorios.")
        
        return cleaned_data
    
    def clean_codigo(self):
        codigo = self.cleaned_data['codigo']
        if not codigo.isdigit():
            raise forms.ValidationError("El código del programa debe contener solo números.")
        return codigo
    
    def save(self):
        """Método para guardar el programa en la base de datos"""
        try:
            programa = Programa.objects.create(
                codigo=self.cleaned_data['codigo'],
                nombre=self.cleaned_data['nombre'],
                nivel_formacion=self.cleaned_data['nivel_formacion'],
                modalidad=self.cleaned_data['modalidad'],
                duracion_meses=self.cleaned_data['duracion_meses'],
                duracion_horas=self.cleaned_data['duracion_horas'],
                descripcion=self.cleaned_data['descripcion'],
                competencias=self.cleaned_data['competencias'],
                perfil_egreso=self.cleaned_data['perfil_egreso'],
                requisitos_ingreso=self.cleaned_data['requisitos_ingreso'],
                centro_formacion=self.cleaned_data['centro_formacion'],
                regional=self.cleaned_data['regional'],
                estado=self.cleaned_data['estado'],
                fecha_creacion=self.cleaned_data['fecha_creacion'],
                fecha_registro=self.cleaned_data['fecha_registro']
            )
            return programa
        except Exception as e:
            raise forms.ValidationError(f"Error al crear el programa: {str(e)}")