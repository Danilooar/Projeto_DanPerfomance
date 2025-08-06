from django.db import models
from django.conf import settings

class Registros_Habitos(models.Model):
    Habito = models.CharField(max_length=200)
    Descricao = models.TextField()
    Data_Criação = models.DateTimeField(auto_now_add=True)
    Concluido = models.BooleanField(default=False)
    Data_Conclusao = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        unique_together = ('Habito', 'Data_Criação')  # Ou ('Habito', 'Data_Conclusao')
    
    def __str__(self):
        return self.Habito


class tarefas(models.Model):
    Tarefa = models.CharField(max_length=200)
    Descricao = models.TextField()
    Data_Criação = models.DateTimeField(auto_now_add=True)
    Concluido = models.BooleanField(default=False)
    Usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.Tarefa