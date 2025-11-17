from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # URL para a página inicial
    path('', views.home, name='home'),
    # URL para a lista de alunos
    path('alunos/', views.AlunoListView.as_view(), name='lista_alunos'),
    # URL para a lista de cursos
    path('cursos/', views.CursoListView.as_view(), name='lista_cursos'),
]