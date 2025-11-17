from django.shortcuts import render
from django.views.generic import ListView, TemplateView
from .models import Aluno, Curso

# View para a página inicial
def home(request):
    total_alunos = Aluno.objects.count()
    total_cursos = Curso.objects.count()

    # Calcular total de matrículas (relacionamentos entre alunos e cursos)
    total_matriculas = sum(aluno.cursos.count() for aluno in Aluno.objects.all())

    context = {
        'total_alunos': total_alunos,
        'total_cursos': total_cursos,
        'total_matriculas': total_matriculas,
    }

    return render(request, 'core/home.html', context)

# View para listar Alunos
class AlunoListView(ListView):
    model = Aluno
    template_name = 'core/lista_alunos.html'
    context_object_name = 'alunos'

# View para listar Cursos
class CursoListView(ListView):
    model = Curso
    template_name = 'core/lista_cursos.html'
    context_object_name = 'cursos'