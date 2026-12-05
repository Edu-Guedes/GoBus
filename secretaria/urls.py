from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views
from .auth_views import secretaria_login

app_name = "secretaria"
urlpatterns = [
    path("secretaria/login/", secretaria_login, name="login"),
    path("secretaria/logout/", LogoutView.as_view(next_page="core:inicio"), name="logout"),
    path("secretaria/", views.painel_view, name="painel"),
    path("secretaria/lista-diaria/", views.lista_diaria, name="lista_diaria"),
    path("secretaria/passageiros/", views.passageiros_lista, name="passageiros"),
    path("secretaria/passageiros/<int:passageiro_id>/editar/", views.passageiro_editar, name="passageiro_editar"),
    path("secretaria/passageiros/<int:passageiro_id>/documento/", views.documento_passageiro, name="documento_passageiro"),
    path("secretaria/passageiros/<int:passageiro_id>/<str:situacao>/", views.avaliar_passageiro, name="avaliar"),
    path("secretaria/motoristas/", views.motoristas_lista, name="motoristas"),
    path("secretaria/motoristas/novo/", views.motorista_form, name="motorista_novo"),
    path("secretaria/motoristas/<int:pk>/editar/", views.motorista_form, name="motorista_editar"),
    path("secretaria/onibus/", views.onibus_lista, name="onibus"),
    path("secretaria/onibus/novo/", views.onibus_form, name="onibus_novo"),
    path("secretaria/onibus/<int:pk>/editar/", views.onibus_form, name="onibus_editar"),
    path("secretaria/rotas/", views.rotas_lista, name="rotas"),
    path("secretaria/rotas/novo/", views.rota_form, name="rota_nova"),
    path("secretaria/rotas/<int:pk>/editar/", views.rota_form, name="rota_editar"),
    path("secretaria/contratos/", views.contratos_lista, name="contratos"),
    path("secretaria/contratos/novo/", views.contrato_form, name="contrato_novo"),
    path("secretaria/contratos/<int:pk>/editar/", views.contrato_form, name="contrato_editar"),
    path("secretaria/declaracoes/", views.declaracoes_lista, name="declaracoes"),
    path("secretaria/declaracoes/emitir/", views.declaracao_form, name="declaracao_nova"),
    path("secretaria/declaracoes/<int:pk>/imprimir/", views.declaracao_imprimir, name="declaracao_imprimir"),
    path("secretaria/avisos/", views.avisos_lista, name="avisos"),
    path("secretaria/avisos/novo/", views.aviso_form, name="aviso_novo"),
    path("secretaria/excluir/<str:tipo>/<int:pk>/", views.excluir, name="excluir"),
]
