"""
URL configuration for Api_biblioteca project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from biblioteca.views import AutorViewset, CategoriaViewset, LibroViewset, EjemplarViewset, UsuarioViewset, PrestamoViewset, ReservaViewset, MultaViewset, PersonalViewset, RegistroViewset
#autor categoria libro ejemplar usuario, prestamo, reserva, multa, personal, registro actividad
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
    
        # 🔐 JWT Auth
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
