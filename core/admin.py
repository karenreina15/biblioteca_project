from django.contrib import admin
from .models import *


class LibroInline(admin.TabularInline):
    model = Libro
    extra = 0

class ResenaInline(admin.TabularInline):
    model =Resena
    extra =0

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'nacionalidad')
    search_fields = ('^nombre',)
    inlines = [LibroInline]

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display =('titulo', 'fecha_publicacion', 'resumen', 'autor')
    search_fields = ('^titulo',)
    inlines = [ResenaInline]

@admin.register(Resena)
class ResenaAdmin(admin.ModelAdmin):
    list_display =('texto','calificacion', 'fecha', 'libro')
    search_fields = ('^calificacion',)

