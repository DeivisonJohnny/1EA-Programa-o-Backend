from django.db import models

class Curso(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.titulo

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    sobrenome = models.CharField(max_length=100)
    email = models.EmailField(unique=True, help_text="O e-mail deve ser único.")
    
    cursos = models.ManyToManyField(
        Curso, 
        related_name="alunos",
        blank=True
    )

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"