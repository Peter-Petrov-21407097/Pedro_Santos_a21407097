from django.contrib import admin
from .models import Receita, Ingrediente


@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)


@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tempo_preparacao')
    search_fields = ('titulo',)
    filter_horizontal = ('ingredientes', 'favoritos')