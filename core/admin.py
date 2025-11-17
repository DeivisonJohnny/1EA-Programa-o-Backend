from django.contrib import admin
from .models import Aluno, Curso

# Registra o Aluno no Admin
@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sobrenome', 'email')
    search_fields = ('nome', 'sobrenome', 'email')
    filter_horizontal = ('cursos',) 

# Registra o Curso no Admin (NOVO)
@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('titulo',)
    search_fields = ('titulo',)