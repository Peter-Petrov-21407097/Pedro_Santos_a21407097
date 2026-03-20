from django.contrib import admin
from .models import PT, Membro, SessaoTreino


@admin.register(PT)
class PTAdmin(admin.ModelAdmin):
    list_display = ('nome', 'especialidade')
    search_fields = ('nome', 'especialidade')


@admin.register(Membro)
class MembroAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email')
    search_fields = ('nome', 'email')


@admin.register(SessaoTreino)
class SessaoTreinoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'pt', 'data', 'hora')
    list_filter = ('data', 'pt')
    search_fields = ('cliente__nome', 'pt__nome')