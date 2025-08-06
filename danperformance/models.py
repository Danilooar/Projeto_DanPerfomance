from django.db import models
import account
from account.models import UserLogin
from django.db import models
from django.contrib.auth import get_user_model

class TreinoBR(models.Model):
    usuario = models.ForeignKey(
        'account.UserLogin', 
        on_delete=models.CASCADE,
        related_name='treinos'
    )
    modalidade = models.CharField(max_length=20)  # 'musculacao', 'corrida', etc
    duracao = models.DurationField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    
   
    como_sente = models.TextField(blank=True)
    
    membro = models.CharField(max_length=100, blank=True, null=True)
    exercicios = models.TextField(blank=True, null=True)
    
    # Campos para outras modalidades
    distancia = models.PositiveIntegerField(blank=True, null=True)
    pace = models.CharField(max_length=50, blank=True, null=True)
    frequencia_cardiaca = models.IntegerField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.usuario} - {self.modalidade} - {self.duracao}"
    
    
    ''' PARTE DA DIETA E MACROS '''
   

User = get_user_model()

class DietaBR(models.Model):
    usuario = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='dietas'
    )
    data = models.DateField()
    calorias = models.PositiveIntegerField()
    proteinas = models.PositiveIntegerField()
    carboidratos = models.PositiveIntegerField()
    gorduras = models.PositiveIntegerField()
    
    class Meta:
        verbose_name = "Dieta"
        verbose_name_plural = "Dietas"
        ordering = ['-data']  # Ordena por data decrescente por padrão
    
    def __str__(self):
        return f"{self.usuario.username} - {self.data.strftime('%d/%m/%Y')} - {self.calorias} kcal"