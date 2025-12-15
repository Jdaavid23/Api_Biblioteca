from django.db import models
# Create your models here.
"""
Modelos imprescindibles del sistema de la biblioteca.

Se define las entidades centrales como lo serian libros, autores, usuarios y prestamos, reservas y multas
desde luego sus relaciones y aclaraciones sobre un par de funciones internas.
"""
class Autor(models.Model):
    nombre=models.CharField(max_length=30)
    apellido=models.CharField(max_length=30)
    nacimiento=models.DateField()
    pais=models.CharField(max_length=51)
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
    
class Categoria(models.Model):
    nombre=models.CharField(max_length=30)
    descripcion=models.TextField(max_length=200)
    def __str__(self):
        return f"{self.nombre}"
    
#Creamos funcion para verificar que no nos hagan trampas con el año, que coloque uno invalido, ya sea muy antiguo, casi ireal o futurista
from datetime import datetime
from django.core.exceptions import ValidationError
def validar_anio(value):
    actual=datetime.now().year
    if value < 1000 or value > actual:#ese 1000 es teniendo en cuenta que no hayan libros TAN antiguos
        raise ValidationError('Sorry, el año de publicacion no encaja con las condiciones.')#usamos raise para lanzar una excepcion
    
class Libro(models.Model):
    titulo=models.CharField(max_length=50)
    descripcion=models.TextField(max_length=300)
    isbn=models.CharField(max_length=20, unique=True)
    anio_publicacion=models.PositiveIntegerField(validators=[validar_anio])
    IDIOM=[#colocamos solo los idiomas que tenemos disponibles en los libros justamente para reducir la posibilidad de error
        ('a', 'Español'),
        ('b','Inglés'),
        ('c', 'Portuges'),
    ]
    idioma=models.CharField(max_length=1, choices=IDIOM)
    EDITORI=[
    ('a', 'Angosta Editores'),
    ('b', 'Babel Libros'),
    ('c', 'Cataplum Libros'),
    ('d', 'Cangrejo Editorial'),
    ('e', 'Ediciones B Colombia'),
    ('f', 'Editorial Arte Dos Gráfico'),
    ('g', 'Editorial El Peregrino'),
    ('h', 'Editorial El Tiempo'),
    ('i', 'Editorial Intermedio'),
    ('j', 'Editorial La Silueta'),
    ('k', 'Editorial Libros Y Libros S.A.S.'),
    ('l', 'Editorial Mutante'),
    ('m', 'Editorial Vestigio'),
    ('n', 'Ediciones SM Colombia'),
    ('o', 'Ediciones Uninorte'),
    ('p', 'Fondo Editorial EIA'),
    ('q', 'Fundación Nuestras Voces'),
    ('r', 'Gato Malo'),
    ('s', 'Grupo Editorial Norma'),
    ('t', 'Grupo Océano Colombia'),
    ('u', 'Grupo Santillana Colombia'),
    ('v', 'Editorial Planeta Colombia'),
    ('w', 'Panamericana Editorial'),
    ('x', 'Editorial Universidad de Antioquia'),
    ('y', 'Editorial Universidad del Atlántico'),
    ('z', 'Editorial Universidad del Cartagena'),
    ('aa', 'Editorial Universidad del Norte Caribe'),
    ('ab', 'Editorial Universidad de Córdoba'),
    ('ac', 'Editorial Universidad de La Salle'),
    ('ad', 'Editorial Universidad de Medellín'),
    ('ae', 'Editorial Universidad de Nariño'),
    ('af', 'Editorial Universidad del Quindío'),
    ('ag', 'Editorial Universidad Libre'),
    ('ah', 'Editorial Universidad Externado de Colombia'),
    ('ai', 'Editorial Universidad Jorge Tadeo Lozano'),
    ('aj', 'Editorial Universidad Piloto de Colombia'),
    ('ak', 'Editorial Universidad Santo Tomás'),
    ('al', 'Editorial Universidad Tecnológica de Pereira (UTP)'),
    ('am', 'Editorial Universidad de San Buenaventura'),
    ('an', 'Editorial UNIMINUTO'),
    ('ao', 'La Jaula'),
    ('ap', 'Rey Naranjo Editores'),
    ]
    editorial=models.CharField(max_length=2, choices=EDITORI)
#relaciones
    autor=models.ManyToManyField('Autor', related_name='autores')
    categoria=models.ManyToManyField('Categoria', related_name='categorias')
    def __str__(self):
        return f"{self.titulo}"


from django.core.validators import MinLengthValidator
class Ejemplar(models.Model):
    #llave foranea con relacion uno a muchos con libro
    libro=models.ForeignKey('Libro', on_delete=models.CASCADE, related_name='libros')
    codigo=models.CharField(max_length=8, validators=[MinLengthValidator(7)], unique=True)
    ESTAD=[
        ('a', 'Disponible'),
        ('b', 'Prestado'),
        ('c', 'Daniado'),
        ('d', 'Perdido'),
    ]
    estado=models.CharField(max_length=1, choices=ESTAD)
    ubicacion=models.CharField(max_length=100)
    def __str__(self):
        return f"el libro {self.libro} con su estado: {self.estado}"
    
class Usuario(models.Model):
    nombre=models.CharField(max_length=30)
    apellido=models.CharField(max_length=30)
    email=models.EmailField(unique=True)
    telefono=models.CharField(max_length=10)
    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Prestamo(models.Model):
    ejemplar=models.ForeignKey('Ejemplar', on_delete=models.CASCADE, related_name='ejemplares')
    usuario=models.ForeignKey('Usuario', on_delete=models.CASCADE, related_name='usuarios')
    fecha_prestamo=models.DateField(auto_now_add=True)
    fecha_limite=models.DateField()
    fecha_devolucion=models.DateField(null=True, blank=True)
    ESTAD=[
        ('a', 'Prestado'),
        ('b', 'Devuelto'),
        ('c', 'Atrasado'),
    ]
    estado=models.CharField(max_length=1, choices=ESTAD)
    def __str__(self):
        return f"El ejemplar {self.ejemplar} fue prestado a {self.usuario} el dia {self.fecha_prestamo}"
    
class Reserva(models.Model):
    libro=models.ForeignKey('Libro', on_delete=models.CASCADE, related_name='libross')
    usuario=models.ForeignKey('Usuario', on_delete=models.CASCADE, related_name='usuarioss')
    fecha_reserva=models.DateField(auto_now_add=True)
    fecha_expiracion=models.DateField()
    ESTAD=[
        ('a','Pendiente'),
        ('b', 'Completada'),
        ('c', 'Expirada'),
        ('d', 'Cancelada'),
    ]
    estado=models.CharField(max_length=1, choices=ESTAD)
    def __str__(self):
        return f"El libro {self.libro} fue reservado por {self.usuario} el dia {self.fecha_reserva}"

from django.core.validators import MinValueValidator, MaxValueValidator
class Multa(models.Model):
    usuario=models.ForeignKey('Usuario', on_delete=models.CASCADE, related_name='usuariosss')
    prestamo=models.ForeignKey('Prestamo', on_delete=models.CASCADE, related_name='prestamosss')
    monto=models.DecimalField(validators=[#max_digits y decimal_places solo EXISTEN con decimalField
        MaxValueValidator(100000.00),
        MinValueValidator(20000.00)
    ], max_digits=9, decimal_places=2)
    motivo=models.TextField(max_length=200)
    pagado=models.BooleanField(default=False)
    def __str__(self):
        return f"{self.usuario} {self.monto}"

class Personal(models.Model):
    nombre=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    RO=[
        ('a', 'Administrador'),
        ('b', 'Bibliotecario'),
    ]
    rol=models.CharField(max_length=1, choices=RO)
    def __str__(self):
        return f"{self.nombre} {self.rol}"


class RegistroActividad(models.Model):
    personal=models.ForeignKey('Personal', on_delete=models.CASCADE, related_name='personas_staff')
    ACCIO=[
        ('a', 'Crear'),
        ('b', 'Editar'),
        ('c', 'Eliminar'),
        ('d', 'Prestar'),
        ('e', 'Devolver'),
        ('f', 'Reservar'),
        ('g', 'Cancelar Reserva'),
        ('o', 'Otra'),   
        ]
    accion=models.CharField(max_length=1, choices=ACCIO)
    ENTID=[
        ('a', 'Libro'),
        ('b', 'Ejemplar'),
        ('c', 'Préstamo'),
        ('d', 'Reserva'),
        ('e', 'Usuario'),
        ('f', 'Multa'),
        ('g', 'Otro'),
    ]
    entidad=models.CharField(max_length=1, choices=ENTID)
    entidad_id = models.PositiveIntegerField()
    fecha = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.personal} {self.accion} )"









