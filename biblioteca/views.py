from django.shortcuts import render
from rest_framework import viewsets
from .models import Autor, Categoria, Libro, Ejemplar, Usuario, Prestamo, Reserva, Multa, Personal, RegistroActividad
from .serializers import AutorSerializer, CategoriaSerializer, LibroSerializer, EjemplarSerializer, UsuarioSerializer, PrestamoSerializer, ReservaSerializer, MultaSerializer, PersonalSerializer, RegistroSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
"""
Vistas de la api de biblioteca

Este archivo crea los ViewSets basados en Django Rest Framework, expone operaciones CRUD
sobre los modelos principales de la api biblioteca, ademas que se incorpora una capa de seguridad,
usando los permisos de solo lectura para usuarios no autenticados.
"""


class AutorViewset(viewsets.ModelViewSet):
    queryset=Autor.objects.all()
    serializer_class=AutorSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]
    
class CategoriaViewset(viewsets.ModelViewSet):
    queryset=Categoria.objects.all()
    serializer_class=CategoriaSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]


class LibroViewset(viewsets.ModelViewSet):
    queryset=Libro.objects.all()
    serializer_class=LibroSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

class EjemplarViewset(viewsets.ModelViewSet):
    queryset=Ejemplar.objects.all()
    serializer_class=EjemplarSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

#usuario prestamo reserva multa personal registroactividad
class UsuarioViewset(viewsets.ModelViewSet):
    queryset=Usuario.objects.all()
    serializer_class=UsuarioSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]
    
class PrestamoViewset(viewsets.ModelViewSet):
    queryset=Prestamo.objects.all()
    serializer_class=PrestamoSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

class ReservaViewset(viewsets.ModelViewSet):
    queryset=Reserva.objects.all()
    serializer_class=ReservaSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

class MultaViewset(viewsets.ModelViewSet):
    queryset=Multa.objects.all()
    serializer_class=MultaSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]
    
class PersonalViewset(viewsets.ModelViewSet):
    queryset=Personal.objects.all()
    serializer_class=PersonalSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

class RegistroViewset(viewsets.ModelViewSet):
    queryset=RegistroActividad.objects.all()
    serializer_class=RegistroSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]


