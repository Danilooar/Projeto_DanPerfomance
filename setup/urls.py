from django.urls import path
from django.contrib import admin  # Importe o módulo admin
from danperformance.views import HomePageView
from account.views import (
    UserRegistrationView,
    UserLoginView,
    CustomLogoutView,
    PasswordChangeSuccessView
)
from setup import settings
from danperformance.views import TreinoListView, TreinoCreateView
from danperformance.views import DietaListView, DietaCreateView, DietaUpdateView, DietaDeleteView   
from habitos.views import (
    HabitoListView,HabitoCreateView, HabitoUpdateView, HabitoDeleteView,
    TarefaListView, TarefaCreateView, TarefaUpdateView, TarefaDeleteView
)   

urlpatterns = [
    path('admin/', admin.site.urls),  # Adicione esta linha para o admin
    path('', HomePageView.as_view(), name='home'),
    path('treino/', TreinoCreateView.as_view(), name='treinolist'),
    path('home/', HomePageView.as_view(), name='home'),
    
    path('habitos/', HabitoListView.as_view(), name='habitos'),
    path('habitos/create/', HabitoCreateView.as_view(), name='criar_habito'),
    path('habitos/update/<int:pk>/', HabitoUpdateView.as_view(), name='editar_habito'),
    path('habitos/delete/<int:pk>/', HabitoDeleteView.as_view(), name='deletar_habito'),
    path('habitos/tarefas/', TarefaListView.as_view(), name='tarefas'),
    path('habitos/tarefas/create/', TarefaCreateView.as_view(), name='criar_tarefa'),
    path('habitos/tarefas/update/<int:pk>/', TarefaUpdateView.as_view(), name='editar_tarefa'),
    path('habitos/tarefas/delete/<int:pk>/', TarefaDeleteView.as_view(), name='deletar_tarefa'),
    
    
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('password-change-done/', PasswordChangeSuccessView.as_view(), name='password_change_done'),
    
    path('dieta/',DietaListView.as_view() , name='dieta'),
    path('dieta/create/', DietaCreateView.as_view(), name='criar'),
    path('dieta/update/<int:pk>/', DietaUpdateView.as_view(), name='editar'),
    path('dieta/delete/<int:pk>/', DietaDeleteView.as_view(), name='deletar'),
]