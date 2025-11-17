from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # URL para a lista de alunos
    path('alunos/', views.AlunoListView.as_view(), name='lista_alunos'),
    # URL para a lista de cursos (NOVO)
    path('cursos/', views.CursoListView.as_view(), name='lista_cursos'),
]