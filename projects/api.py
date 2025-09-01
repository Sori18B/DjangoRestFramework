from .models import Project # el modelo creadoo
from rest_framework import viewsets, permissions
from .serializers import ProjectSerializer #el serializer creadoo

class ProjectViewSet(viewsets.ModelViewSet): #Es como un “combo” de DRF que ya trae implementadas TODAS las operaciones CRUD completas
    queryset = Project.objects.all() # “toma todos los objetos del modelo Project”.
    permission_classes = [permissions.AllowAny] #Para definir las reglas de acceso a la API
    serializer_class = ProjectSerializer #Qué serializer debe usar para convertir el modelo en JSON y viceversa.