from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Registros_Habitos, tarefas

# Views para Hábitos
class HabitoListView(ListView):
    model = Registros_Habitos  # Corrigido: model no singular
    template_name = 'habitos.html'
    context_object_name = 'habitos'
    
    def get_queryset(self):
        return Registros_Habitos.objects.all()
  
class HabitoCreateView(CreateView):
    model = Registros_Habitos
    template_name = 'habitos/habito_form.html'
    fields = ['Habito', 'Descricao', 'Concluido', 'Data_Conclusao']
    success_url = '/habitos/'
  
class HabitoUpdateView(UpdateView):
    model = Registros_Habitos
    template_name = 'habitos/habito_form.html'
    fields = ['Habito', 'Descricao', 'Concluido', 'Data_Conclusao']
    success_url = '/habitos/'
  
class HabitoDeleteView(DeleteView):
    model = Registros_Habitos
    template_name = 'habitos/habito_confirm_delete.html'
    success_url = '/habitos/'

# Views para Tarefas
class TarefaListView(ListView):
    model = tarefas
    template_name = 'habitos/habitos.html'  # Verifique se é o mesmo template ou se precisa ser diferente
    context_object_name = 'tarefas'
    
    def get_queryset(self):
        return tarefas.objects.all()
  
class TarefaCreateView(CreateView):
    model = tarefas
    template_name = 'habitos/tarefa_form.html'
    fields = ['Tarefa', 'Descricao', 'Concluido', 'Usuario']
    success_url = '/habitos/tarefas/'
  
class TarefaUpdateView(UpdateView):
    model = tarefas
    template_name = 'habitos/tarefa_form.html'
    fields = ['Tarefa', 'Descricao', 'Concluido', 'Usuario']
    success_url = '/habitos/tarefas/'
    
class TarefaDeleteView(DeleteView):
    model = tarefas
    template_name = 'habitos/tarefa_confirm_delete.html'
    success_url = '/habitos/tarefas/'