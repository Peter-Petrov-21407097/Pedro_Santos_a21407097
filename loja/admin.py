from django.contrib import admin
from .models import Categoria, Produto, Cliente, Morada, Pedido, ItemPedido


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'categoria')
    list_filter = ('categoria',)
    search_fields = ('nome',)


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email')
    search_fields = ('nome', 'email')


@admin.register(Morada)
class MoradaAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'rua', 'cidade', 'codigo_postal')
    search_fields = ('cliente__nome', 'cidade')


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'data_criacao')
    list_filter = ('data_criacao',)
    search_fields = ('cliente__nome',)


@admin.register(ItemPedido)
class ItemPedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'produto', 'quantidade')
    list_filter = ('produto',)
    search_fields = ('produto__nome', 'pedido__cliente__nome')