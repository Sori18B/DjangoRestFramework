from rest_framework import routers #generan rutas automáticamente a partir de un ViewSet.
from .api import ProjectViewSet # el ProjectViewSet que ya define todo el CRUD.

router = routers.DefaultRouter()

router.register('api/projects', ProjectViewSet, 'projects') #el router crea automáticamente TODAS las rutas

urlpatterns = router.urls #es la lista de rutas que Django usará.