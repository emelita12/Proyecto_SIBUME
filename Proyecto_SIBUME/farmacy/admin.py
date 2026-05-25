# * admin.py — registra CarritoItem para poder verlo y gestionarlo desde /admin/
# * El modelo Medicamento ya no existe en la BD, por eso no se registra aquí.

from django.contrib import admin
from .models import CarritoItem


@admin.register(CarritoItem)
class CarritoItemAdmin(admin.ModelAdmin):
    # * columnas visibles en la lista del admin
    list_display = ('usuario', 'med_nombre', 'med_concentracion', 'med_ubicacion', 'cantidad')
    list_filter = ('usuario', 'med_ubicacion')
    search_fields = ('med_nombre',)
