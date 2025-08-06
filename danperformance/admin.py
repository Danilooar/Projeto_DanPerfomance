
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import TreinoBR

admin.site.register(TreinoBR)
class TreinoBR(UserAdmin):
    list_display = ('usuario', 'modalidade', 'duracao', 'data_criacao')
    search_fields = ('usuario__nome', 'modalidade', 'data_criacao')
    readonly_fields = ('senha',)
    
 
    def get_readonly_fields(self, request, obj=None):
        readonly_fields = super().get_readonly_fields(request, obj)