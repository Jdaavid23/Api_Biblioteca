# Api Biblioteca- Django Rest Framework

Api Rest desarrollada con Django Rest Framework para la gestión de una biblioteca, admite funcionalidades como administrar libros, autores,
usuarios, prestamos, reservas y multas. Ademas con una capa de seguridad al integrar autenticación mediante JWT.

---

# Tecnologias usadas:

-Python 3
-Django
-Django Rest Framework
-Simple JWT
-Sqlite
-Git y Git Hub

---


## Funcionalidades:
- CRUD de:
  - Autores
  - Categorías
  - Libros
  - Ejemplares
  - Usuarios
  - Préstamos
  - Reservas
  - Multas
  - Personal
  - Registro de actividades
- Validaciones personalizadas (año de publicación)
- Relaciones entre modelos (OneToMany y ManyToMany)
- Autenticación con JWT
- Permisos: lectura pública y escritura autenticada

---

La Api utiliza **JSON Web Tokens (JWT) **.

EndPoints disponibles:
-Obtener Token; `/api/token/`
-Refrescar Token; `/api/token/refresh/`

Los usuarios no autenticados solo pueden leer datos, para crear, modificar, o eliminar datos es necesaria la autenticacion.

##  Endpoints principales

| Recurso | Endpoint |
|-------|---------|
| Autores | `/autor/` |
| Categorías | `/categoria/` |
| Libros | `/libro/` |
| Ejemplares | `/ejemplar/` |
| Usuarios | `/usuario/` |
| Préstamos | `/prestamo/` |
| Reservas | `/reserva/` |
| Multas | `/multa/` |
| Personal | `/personal/` |
| Registro | `/registro/` |

---

## Instalacion

1.Clonar el repositorio git clone 
https://github.com/Jdaavid23/Api_Biblioteca.git
2.Crear entorno virtual y dependencias
pip install -r requirements.txt
3.Ejecutar migraciones 
python manage.py migrate


## Estado del proyecto
En desarrollo
El proyecto ira obteniendo mejoras a medida que se consigan mejores practicas y funcionalidades.

# Autor
Juan David
Jdaavid23

