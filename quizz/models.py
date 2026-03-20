from django.db import models
from django.contrib.auth.models import User


class Quiz(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)

    def __str__(self):
        return self.titulo


class Pergunta(models.Model):
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='perguntas'
    )
    texto = models.CharField(max_length=255)

    def __str__(self):
        return self.texto


class OpcaoResposta(models.Model):
    pergunta = models.ForeignKey(
        Pergunta,
        on_delete=models.CASCADE,
        related_name='opcoes'
    )
    texto = models.CharField(max_length=255)
    correta = models.BooleanField(default=False)

    def __str__(self):
        return self.texto


class TentativaQuiz(models.Model):
    utilizador = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tentativas_quiz'
    )
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='tentativas'
    )
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.utilizador.username} - {self.quiz.titulo}"


class RespostaUtilizador(models.Model):
    tentativa = models.ForeignKey(
        TentativaQuiz,
        on_delete=models.CASCADE,
        related_name='respostas'
    )
    pergunta = models.ForeignKey(
        Pergunta,
        on_delete=models.CASCADE
    )
    opcao_escolhida = models.ForeignKey(
        OpcaoResposta,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.tentativa.utilizador.username} - {self.pergunta.texto}"