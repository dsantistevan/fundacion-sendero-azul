from django.db import models

# Create your models here.
class beneficiario(models.Model):
    id = models.AutoField(primary_key=True)
    nombres = models.CharField(max_length=100, verbose_name='Nombres', null=True)
    apellidos = models.CharField(max_length=100, verbose_name='Apellidos', null=True)
    cedula = models.CharField(max_length=100, verbose_name='Cédula', null=True)
    direccion = models.CharField(max_length=100, verbose_name='Dirección', null=True)
    telefono = models.CharField(max_length=100, verbose_name='Teléfono', null=True)
    correo = models.CharField(max_length=100, verbose_name='Correo', null=True)
    fecha_nacimiento = models.CharField(max_length=100, verbose_name='Fecha_Nacimiento', null=True)
    edad = models.CharField(max_length=20, verbose_name='Edad', null=True)
    nombre_del_padre = models.CharField(max_length=100, verbose_name='Nombre del Padre', null=True)
    nombre_de_la_madre = models.CharField(max_length=100, verbose_name='Nombre de la Madre', null=True)
    contacto1 = models.CharField(max_length=100, verbose_name='Contacto 1', null=True)
    contacto2 = models.CharField(max_length=100, verbose_name='Contacto 2', null=True)
    imagen = models.ImageField(upload_to='imagenes/',verbose_name='Imagen', null=True)
    descripcion = models.TextField(verbose_name='descripcion', null=True)

    def __str__(self):
        fila = "Título: " + self.nombres + " - " + "Apellidos " + self.apellidos + " - " + "Cédula " + self.cedula
        return fila
    
    def delete(self, using = None, keep_parents = False):
        self.imagen.storage.delete(self.imagen.name)
        super().delete()