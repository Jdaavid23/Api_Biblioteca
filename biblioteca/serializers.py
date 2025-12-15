from rest_framework import serializers
from .models import Autor, Categoria, Libro, Ejemplar, Usuario, Prestamo, Reserva, Multa, Personal, RegistroActividad
"""
Creamos el archivo Serializer

Creamos el archivo serializer, que define los serializer basados en Django Rest Framework,
los cuales se encargan de convertir cada uno de estos modelos en representaciones JSON, y viceversa 
de esta forma logrando la validacion y el intercambio de los datos entre la Api y los clientes.

"""

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model=Autor
        fields='__all__'
        
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model=Categoria
        fields='__all__'

class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model=Libro
        fields='__all__'

class EjemplarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Ejemplar
        fields='__all__'
        
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model=Usuario
        fields='__all__'

class PrestamoSerializer(serializers.ModelSerializer):
    class Meta:
        model=Prestamo
        fields='__all__'
        
class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model=Reserva
        fields='__all__'    

class MultaSerializer(serializers.ModelSerializer):
    class Meta:
        model=Multa
        fields='__all__'

class PersonalSerializer(serializers.ModelSerializer):
    class Meta:
        model=Personal
        fields='__all__'

class RegistroSerializer(serializers.ModelSerializer):
    class Meta:
        model=RegistroActividad
        fields='__all__'
