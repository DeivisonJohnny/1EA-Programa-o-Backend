from django.shortcuts import render
from django.views.generic import ListView
from .models import Aluno, Curso

# View para listar Alunos
class AlunoListView(ListView):
    model = Aluno
    template_name = 'core/lista_alunos.html'
    context_object_name = 'alunos'

# View para listar Cursos (NOVO)
class CursoListView(ListView):
    model = Curso
    template_name = 'core/lista_cursos.html'
    context_object_name = 'cursos'