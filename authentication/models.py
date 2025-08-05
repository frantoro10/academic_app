from django.db import models
from django.contrib.auth.models import AbstractUser

# Aqui definimos los tipos de usuario usando TextChoices. Lo que nos permite definir un conjunto de opciones para el campo user_type, ademas de evitar errores de tipeo. La autenticación se maneja a través de Django, por lo que no es necesario definir un campo de contraseña aquí. 

class UserType(models.TextChoices):
    """ Enum para definir los tipos de usuario.
        Se usa TextChoices para evitar errores de tipeo al asignar el tipo de usuario."""
    # Define los tipos de usuario usando tuplas.
    STUDENT = 'STUDENT', 'Student'
    TEACHER = 'TEACHER', 'Teacher'
    ADMIN = 'ADMIN', 'Admin'

class User(AbstractUser):
    """ Hereda de AbstractUser, que ya incluye: username, first_name, last_name, email, password, etc.  
        Se agrega campo para definir el tipo de usuario (usando TextChoices para evitar errores de tipeo)"""
    
    user_type = models.CharField(
        max_length=10,
        choices=UserType.choices,
        default=UserType.STUDENT
    )
    
    # Aquí podríamos agregar otros campos comunes a todos los usuarios,
    # pero por ahora, solo necesitamos el tipo.
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.user_type})"
    
    
# Modelos de Perfiles y relaciones uno a uno con el modelo User. Cada perfil puede tener campos específicos según el tipo de usuario.

class AdministratorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='admin_profile')
    # Aquí podríamos agregar campos específicos para el perfil de administrador.
    
    def __str__(self):
        return f"Perfil de Administrador de {self.user.first_name} {self.user.last_name}"
    
class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    # Aquí podríamos agregar campos específicos para el perfil de profesor.

    def __str__(self):
        return f"Perfil de Profesor de {self.user.first_name} {self.user.last_name}"

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    # Aquí podríamos agregar campos específicos para el perfil de estudiante.

    def __str__(self):
        return f"Perfil de Estudiante de {self.user.first_name} {self.user.last_name}"