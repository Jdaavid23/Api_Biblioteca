"""
Configuracion de las URLs de la Api

Define rutas de la aplicación usando Django Rest Framework, incluye
EndPoints CRUD generados por routers y los EndPoints de autenticacion
basados en JWT.
"""


from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from biblioteca.views import AutorViewset, CategoriaViewset, LibroViewset, EjemplarViewset, UsuarioViewset, PrestamoViewset, ReservaViewset, MultaViewset, PersonalViewset, RegistroViewset


#Registro de los viewsets en el router
router=DefaultRouter()
router.register('autor', AutorViewset )
router.register('categoria', CategoriaViewset)
router.register('libro', LibroViewset)
router.register('ejemplar', EjemplarViewset)
router.register('usuario', UsuarioViewset)
router.register('prestamo', PrestamoViewset)
router.register('reserva', ReservaViewset)
router.register('multa', MultaViewset)
router.register('personal', PersonalViewset)
router.register('registro', RegistroViewset)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    

#EndPoints de autenticacion JWT
#Permite obtener y refrescar tokens para acceder a vistas protegidas        
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
