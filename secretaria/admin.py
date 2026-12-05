from django.contrib import admin
from .models import Motorista, Rota, Onibus, ContratoMotorista, DeclaracaoAusencia, AvisoTransporte

@admin.register(Motorista)
class MotoristaAdmin(admin.ModelAdmin):
    list_display = ("nome","cpf","telefone","validade_cnh","ativo")
    list_filter = ("ativo",)
    search_fields = ("nome","cpf")

@admin.register(Rota)
class RotaAdmin(admin.ModelAdmin):
    list_display = ("nome","municipio_origem","municipio_destino","ativa")
    list_filter = ("ativa",)
    search_fields = ("nome","municipio_origem","municipio_destino")

@admin.register(Onibus)
class OnibusAdmin(admin.ModelAdmin):
    list_display = ("codigo","prefeitura","motorista","rota","disponivel")
    list_filter = ("disponivel","prefeitura")
    search_fields = ("codigo","placa","prefeitura")

@admin.register(ContratoMotorista)
class ContratoAdmin(admin.ModelAdmin):
    list_display = ("numero","motorista","inicio","fim")
    list_filter = ("fim",)
    search_fields = ("numero","motorista__nome")

@admin.register(DeclaracaoAusencia)
class DeclaracaoAdmin(admin.ModelAdmin):
    list_display = ("data","municipio","onibus","aviso")
    list_filter = ("data","municipio")

@admin.register(AvisoTransporte)
class AvisoAdmin(admin.ModelAdmin):
    list_display = ("titulo","data","transporte_ativo")
    list_filter = ("data","transporte_ativo")
    search_fields = ("titulo","mensagem")
