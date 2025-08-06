from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .forms import TreinoForm
from .models import TreinoBR, DietaBR

@method_decorator(login_required, name='dispatch')
class HomePageView(TemplateView):
    template_name = 'home.html'

#####  VIEWS TREINOS ######

@method_decorator(login_required, name='dispatch')
class TreinoListView(ListView):
    model = TreinoBR
    template_name = 'treinos/treino.html'
    context_object_name = 'treinos'
    
    def get_queryset(self):
        return TreinoBR.objects.filter(usuario=self.request.user)

@method_decorator(login_required, name='dispatch')
class TreinoCreateView(CreateView):
    model = TreinoBR
    form_class = TreinoForm
    template_name = 'treinos/treinos.html'
    success_url = reverse_lazy('treino_list')  # Usando nome da URL
    
    def form_valid(self, form):
        form.instance.usuario = self.request.user  
        return super().form_valid(form)

#####  VIEWS DIETAS ######

@method_decorator(login_required, name='dispatch') 
class DietaListView(ListView):
    model = DietaBR
    template_name = 'dietas/dieta.html'
    context_object_name = 'dietas'
    
    def get_queryset(self):
        return DietaBR.objects.filter(usuario=self.request.user).order_by('-data')

@method_decorator(login_required, name='dispatch')
class DietaCreateView(CreateView):
    model = DietaBR
    fields = ['data', 'calorias', 'proteinas', 'carboidratos', 'gorduras']
    template_name = 'dietas/dieta_form.html'
    success_url = reverse_lazy('dieta')  # Nome consistente
    
    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class DietaUpdateView(UpdateView):
    model = DietaBR
    fields = ['data', 'calorias', 'proteinas', 'carboidratos', 'gorduras']  # Removido 'usuario'
    template_name = 'dietas/dieta_form.html'
    success_url = reverse_lazy('dieta')
    
    def get_queryset(self):
        return DietaBR.objects.filter(usuario=self.request.user)

@method_decorator(login_required, name='dispatch')
class DietaDeleteView(DeleteView):
    model = DietaBR
    template_name = 'dietas/dieta_confirm_delete.html'
    success_url = reverse_lazy('dieta_list')
    
    def get_queryset(self):
        return DietaBR.objects.filter(usuario=self.request.user)