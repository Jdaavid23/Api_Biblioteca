from rest_framework import serializers
from .models import Autor, Categoria, Libro, Ejemplar, Usuario, Prestamo, Reserva, Multa, Personal, RegistroActividad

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
