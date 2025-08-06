
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserLogin

admin.site.register(UserLogin)
class UserLoginAdmin(UserAdmin):
    list_display = ('nome', 'email', 'senha')
    search_fields = ('nome', 'email')
    readonly_fields = ('senha',)
    
 
    def get_readonly_fields(self, request, obj=None):
        readonly_fields = super().get_readonly_fields(request, obj)