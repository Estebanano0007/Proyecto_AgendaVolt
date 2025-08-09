from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Task(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion  = models.TextField(blank=True)
    create = models.DateTimeField(auto_now_add=True)
    datecomplete = models.DateTimeField(null=True, blank=True)
    importante = models.BooleanField(default=False)
    dirrecion = models.CharField(max_length=255, default='')
    telefono = models.CharField(max_length=20, default='')
    nombre_completo = models.CharField(max_length=255, default='')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.titulo + '- by' +  self.user.username