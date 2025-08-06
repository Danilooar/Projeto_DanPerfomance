from django.contrib.auth.views import (
    LoginView, 
    LogoutView,
    PasswordChangeDoneView
)
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import UserLogin
from django.contrib import messages
from django.utils.translation import gettext as _

class UserRegistrationView(CreateView):
    model = UserLogin
    template_name = "account/register.html"
    success_url = reverse_lazy('login')
    fields = ['username', 'email', 'password', 'first_name', 'last_name']
    
    def form_valid(self, form):
        response = super().form_valid(form)
        user = form.instance
        user.set_password(form.cleaned_data['password'])
        user.save()
        messages.success(self.request, _('Registration successful! Please login.'))
        return response

class UserLoginView(LoginView):
    template_name = 'account/login.html'
    redirect_authenticated_user = True
    
    def get_success_url(self):
        return reverse_lazy('home')
    
    def form_valid(self, form):
        messages.success(self.request, _('Welcome back!'))
        return super().form_valid(form)


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('login')  # Redireciona para a URL 'login'

    def dispatch(self, request, *args, **kwargs):
        messages.success(self.request, _('Você saiu com sucesso.'))
        return super().dispatch(request, *args, **kwargs)

class PasswordChangeSuccessView(PasswordChangeDoneView):
    template_name = 'account/password_change_done.html'
    
    def get_success_url(self):
        return reverse_lazy('home')