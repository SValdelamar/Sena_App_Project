from django import forms
from .models import InventarioAula
from . import inventarios


class InventarioAulaForm(forms.ModelForm):
    nombre_elemento = forms.CharField(label='Nombre del Elemento')
    descripcion = forms.TextField(blank=True, label='Descripción Detallada')
    cantidad = forms.PositiveIntegerField(default=1, label='Cantidad')
    numero_serie = forms.CharField(max_length=100, blank=True, label='Número de Serie (si aplica)')
    estado = forms.ChoiceField(choices=inventarios.ESTADO_ELEMENTO_CHOICES, label='Estado del Elemento')
    ubicacion = forms.CharField(label='Ubicación en el Aula')
    categoria = forms.ChoiceField(choices=inventarios.CATEGORIA_CHOICES, label='Categoría del Elemento')
    fecha_adquisicion = forms.DateField(label='Fecha de Adquisición')
    responsable = forms.CharField(label='Responsable/Registrador')
    valor_estimado = forms.DateField(decimal_places=2, blank=True, label='Valor Estimado (€/COP/USD)')
    fecha_registro = forms.DateField(label='Fecha de Registro')
    fecha_ultima_actualizacion = forms.DateTimeField(label='Última Actualización')
    
    def clean(self):
        cleaned_data = super().clean()
        nombre_elemento = cleaned_data.get('nombre_elemento')
        descripcion = cleaned_data.get('descripcion')
        cantidad = cleaned_data.get('cantidad')
        numero_serie = cleaned_data.get('numero_serie')
        estado = cleaned_data.get('estado')
        ubicacion = cleaned_data.get('ubicacion')
        categoria = cleaned_data.get('categoria')
        fecha_adquisicion = cleaned_data.get('fecha_adquisicion')
        responsable = cleaned_data.get('responsable')
        valor_estimado = cleaned_data.get('valor_estimado')
        fecha_registro = cleaned_data.get('fecha_registro')
        fecha_ultima_actualizacion = cleaned_data.get('fecha_ultima_actualizacion')

        if not nombre_elemento or not descripcion or not cantidad or not estado or not ubicacion or not categoria or not fecha_adquisicion or not responsable or not valor_estimado or not fecha_registro or not fecha_ultima_actualizacion:
            raise forms.ValidationError('Todos los campos son obligatorios.')
        
        return cleaned_data
    
    def clean_nombre_elemento(self):
        nombre_elemento = self.cleaned_data.get('nombre_elemento')
        if not nombre_elemento:
            raise forms.ValidationError('El campo Nombre del Elemento es obligatorio.')
        return nombre_elemento
    
    def clean_categoria(self):
        categoria = self.cleaned_data.get('categoria')
        if not categoria:
            raise forms.ValidationError('El campo Categoría del Elemento es obligatorio.')
        return categoria
    
    def clean_ubicacion(self):
        ubicacion = self.cleaned_data.get('ubicacion')
        if not ubicacion:
            raise forms.ValidationError('El campo Ubicación en el Aula es obligatorio.')
        return ubicacion
    
    def clean_estado(self):
        estado = self.cleaned_data.get('estado')
        if not estado:
            raise forms.ValidationError('El campo Estado del Elemento es obligatorio.')
        return estado
    
    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')
        if not cantidad:
            raise forms.ValidationError('El campo Cantidad es obligatorio.')
        return cantidad 
    
    def clean_numero_serie(self):
        numero_serie = self.cleaned_data.get('numero_serie')
        if not numero_serie:
            raise forms.ValidationError('El campo Número de Serie (si aplica) es obligatorio.') 
        return numero_serie 
    
    def clean_fecha_adquisicion(self):
        fecha_adquisicion = self.cleaned_data.get('fecha_adquisicion')
        if not fecha_adquisicion:
            raise forms.ValidationError('El campo Fecha de Adquisición es obligatorio.')    
        return fecha_adquisicion
    
    def clean_responsable(self):
        responsable = self.cleaned_data.get('responsable')
        if not responsable:
            raise forms.ValidationError('El campo Responsable/Registrador es obligatorio.')
        return responsable
    
    def clean_valor_estimado(self):
        valor_estimado = self.cleaned_data.get('valor_estimado')
        if not valor_estimado:
            raise forms.ValidationError('El campo Valor Estimado (€/COP/USD) es obligatorio.')
        return valor_estimado
    
    def clean_fecha_registro(self):
        fecha_registro = self.cleaned_data.get('fecha_registro')
        if not fecha_registro:
            raise forms.ValidationError('El campo Fecha de Registro es obligatorio.')
        return fecha_registro
    
    def clean_fecha_ultima_actualizacion(self):
        fecha_ultima_actualizacion = self.cleaned_data.get('fecha_ultima_actualizacion')
        if not fecha_ultima_actualizacion:
            raise forms.ValidationError('El campo Última Actualización es obligatorio.')    
        return fecha_ultima_actualizacion
    
    def save(self):
        inventarios.objects.create(
            nombre_elemento=self.cleaned_data.get('nombre_elemento'),
            descripcion=self.cleaned_data.get('descripcion'),
            cantidad=self.cleaned_data.get('cantidad'),
            numero_serie=self.cleaned_data.get('numero_serie'),
            estado=self.cleaned_data.get('estado'),
            ubicacion=self.cleaned_data.get('ubicacion'),
            categoria=self.cleaned_data.get('categoria'),
            fecha_adquisicion=self.cleaned_data.get('fecha_adquisicion'),
            responsable=self.cleaned_data.get('responsable'),
            valor_estimado=self.cleaned_data.get('valor_estimado'),
            fecha_registro=self.cleaned_data.get('fecha_registro'),
            fecha_ultima_actualizacion=self.cleaned_data.get('fecha_ultima_actualizacion'),
        )
        
        