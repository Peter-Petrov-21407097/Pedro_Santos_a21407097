from django.db import models

# Create your models here.

class Turma(models.Model):
    nome = models.CharField(max_length=50)
    ano_escolar = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nome} ({self.ano_escolar}º ano)"


class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    turma = models.ForeignKey(
        Turma,
        on_delete=models.CASCADE,
        related_name='alunos'
    )

    def __str__(self):
        return self.nome


class Professor(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    turma = models.OneToOneField(
        Turma,
        on_delete=models.CASCADE,
        related_name='professor'
    )

    def __str__(self):
        return self.nome