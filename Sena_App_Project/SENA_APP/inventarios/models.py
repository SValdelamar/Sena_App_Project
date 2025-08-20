from django.db import models

# Create your models here.
class InventarioAula(models.Model):
    # Opciones para el estado del elemento en el inventario.
    ESTADO_ELEMENTO_CHOICES = [
        ('BUE', 'Bueno'),
        ('REG', 'Regular'),
        ('MAL', 'Malo'),
        ('DAN', 'Dañado'),
        ('PER', 'Perdido'),
    ]

    # Opciones para la categoría o tipo de elemento.
    CATEGORIA_CHOICES = [
        ('MOB', 'Mobiliario'),
        ('EQU', 'Equipo Tecnológico'),
        ('HER', 'Herramienta'),
        ('MAT', 'Material de Consumo'),
        ('LIB', 'Libro/Documentación'),
        ('OTR', 'Otro'),
    ]

    # Campos del modelo
    nombre_elemento = models.CharField(max_length=150, verbose_name='Nombre del Elemento')
    descripcion = models.TextField(blank=True, null=True, verbose_name='Descripción Detallada')
    cantidad = models.PositiveIntegerField(default=1, verbose_name='Cantidad')
    numero_serie = models.CharField(max_length=100, blank=True, null=True, verbose_name='Número de Serie (si aplica)')
    estado = models.CharField(max_length=10, choices=ESTADO_ELEMENTO_CHOICES, default='BUE', verbose_name='Estado del Elemento')
    ubicacion = models.CharField(max_length=100, verbose_name='Ubicación en el Aula')
    categoria = models.CharField(max_length=10, choices=CATEGORIA_CHOICES, default='OTR', verbose_name='Categoría del Elemento')
    fecha_adquisicion = models.DateField(verbose_name='Fecha de Adquisición')
    responsable = models.CharField(max_length=100, blank=True, null=True, verbose_name='Responsable/Registrador')
    valor_estimado = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name='Valor Estimado (€/COP/USD)')
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Registro')
    fecha_ultima_actualizacion = models.DateTimeField(auto_now=True, verbose_name='Última Actualización')

    class Meta:
        verbose_name = 'Elemento de Inventario'
        verbose_name_plural = 'Elementos de Inventario del Aula'
        ordering = ['nombre_elemento', 'ubicacion']
        unique_together = ('nombre_elemento', 'ubicacion', 'numero_serie') # Para evitar duplicados exactos

    def __str__(self):
        # Representación amigable del objeto
        if self.numero_serie:
            return f"{self.nombre_elemento} ({self.numero_serie}) - {self.ubicacion}"
        return f"{self.nombre_elemento} - {self.ubicacion}"

    def esta_disponible(self):
        # Método de ayuda para verificar si el elemento no está dañado o perdido.
        return self.estado not in ['DAN', 'PER']
