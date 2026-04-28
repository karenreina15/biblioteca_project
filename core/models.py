from django.db import models
from django.core.exceptions import ValidationError
class Autor (models.Model):
    nombre =models.CharField (max_length=100)
    nacionalidad = models.CharField(max_length = 100)

    def __str__(self):
        return self.nombre
    
    def clean(self):
        errores= {}
        if self.nombre and self.nombre.strip() == "":
            errores ['nombre'] = "El nombre no puede estar compuesto por solo espacios"

        if self.nacionalidad and self.nacionalidad.strip() == "":
            errores ['nacionalidad'] = "La nacionalidad no puede estar compuesta por solo espacios"

        if errores:
            raise ValidationError(errores)

class Libro (models.Model):
    titulo = models.CharField (max_length= 100)
    fecha_publicacion = models.DateField()
    resumen = models.TextField(max_length=500)
    autor = models.ForeignKey(Autor, models.CASCADE,'libros')

    def __str__ (self):
        return self.titulo
    
    def clean(self):
        errores = {}
        if self.titulo and self.titulo.strip() == "":
            errores['titulo'] = "el titulo del libro no puede estar compuesto por solo espacios"
        if self.resumen and self.resumen.strip() == "":
            errores['resumen'] = "el resumen del libro no puede ser solo espacios"
        if errores:
            raise ValidationError(errores)

class Resena (models.Model):
    texto = models.TextField()
    calificacion = models.IntegerField()
    fecha = models.DateTimeField(True)
    libro = models.ForeignKey (Libro, models.CASCADE, 'resenas')

    def __str__ (self):
        return f"{self.libro.titulo} , {self.calificacion}/5"
    #si la calificacion es mayor que 5 y menor que 0 lanza un error
    def clean(self):
        if self.calificacion is not None:
            if self.calificacion > 5 or self.calificacion <= 0:
                raise ValidationError("la califacion debe de estar en el rango de 1 a 5")