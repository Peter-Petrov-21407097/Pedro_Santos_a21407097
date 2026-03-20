from django.db import models


class PT(models.Model):
    nome = models.CharField(max_length=100)
    especialidade = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Membro(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nome


class SessaoTreino(models.Model):
    pt = models.ForeignKey(
        PT,
        on_delete=models.CASCADE,
        related_name='sessoes'
    )
    cliente = models.ForeignKey(
        Membro,
        on_delete=models.CASCADE,
        related_name='sessoes'
    )
    data = models.DateField()
    hora = models.TimeField()

    class Meta:
        unique_together = ('pt', 'data', 'hora')
        verbose_name = 'Sessão de Treino'
        verbose_name_plural = 'Sessões de Treino'

    def __str__(self):
        return f"{self.cliente} com {self.pt} em {self.data} às {self.hora}"