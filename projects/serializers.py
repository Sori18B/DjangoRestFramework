"""
Convierte datos de Python/Django (objetos de modelos, querysets, etc.) a JSON (para enviarlos por una API).
Y también hace lo contrario: recibe JSON y lo convierte a objetos Python listos para guardarse en la BD.
"""

from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer ): # Generar automáticamente un serializer basado en el modelo.
    class Meta: #Clase interna para definir cómo configurar el serializer
        model = Project #nombre del modelo
        fields = ('id', 'title', 'description', 'technology', 'created_at') #Campos en el modelo (los que aparecerán en el JSON) - Tupla()
        read_only_fields = ('created_at',) # Campo de solo lectura, no actualizar/modificar
        
        

        