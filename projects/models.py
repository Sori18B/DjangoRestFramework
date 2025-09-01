from django.db import models

# Create your models here.
class Project(models.Model): #Tabla Projects y definir el uso de ORM
    # id - Se genera por defecto
    title = models.CharField(max_length=200) #Columnas de la tabla
    description = models.TextField()
    technology = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)