from django.urls import path
from . import views


app_name = 'inventarios'

urlpatterns = [
    path('inventarios/', views.inventarios, name='lista_inventarios'),
    path('agregar/', views.agregar_inventario, name='agregar_inventario'),

]