from django.contrib import admin
from .models import Quiz, Pergunta, OpcaoResposta, TentativaQuiz, RespostaUtilizador


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('titulo',)
    search_fields = ('titulo',)


@admin.register(Pergunta)
class PerguntaAdmin(admin.ModelAdmin):
    list_display = ('texto', 'quiz')
    list_filter = ('quiz',)
    search_fields = ('texto',)


@admin.register(OpcaoResposta)
class OpcaoRespostaAdmin(admin.ModelAdmin):
    list_display = ('texto', 'pergunta', 'correta')
    list_filter = ('correta', 'pergunta__quiz')
    search_fields = ('texto',)


@admin.register(TentativaQuiz)
class TentativaQuizAdmin(admin.ModelAdmin):
    list_display = ('utilizador', 'quiz', 'data')
    list_filter = ('quiz', 'data')
    search_fields = ('utilizador__username', 'quiz__titulo')


@admin.register(RespostaUtilizador)
class RespostaUtilizadorAdmin(admin.ModelAdmin):
    list_display = ('tentativa', 'pergunta', 'opcao_escolhida')
    search_fields = (
        'tentativa__utilizador__username',
        'pergunta__texto',
        'opcao_escolhida__texto',
    )