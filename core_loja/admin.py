from django.contrib import admin
from .models import Empresa, Produto, Cliente # Adicionado Cliente aqui

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ramo')

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'empresa')
    list_filter = ('empresa',)

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin): # Nome corrigido para ClienteAdmin
    list_display = ('nome', 'cpf', 'email', 'telefone', 'cidade', 'ativo') # Campos definidos
    list_filter = ('empresa', 'ativo') # Filtro extra para ajudar a organizar por empresa