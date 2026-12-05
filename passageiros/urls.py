from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = "passageiros"

urlpatterns = [
    path("passageiro/cadastro/", views.cadastro_view, name="cadastro"),
    path("passageiro/login/", views.login_view, name="login"),
    path("passageiro/logout/", LogoutView.as_view(next_page="core:inicio"), name="logout"),
    path("passageiro/conta/", views.inicio_conta_view, name="inicio_conta"),
    path("passageiro/<int:passageiro_id>/", views.inicio_view, name="inicio"),
    path("passageiro/<int:passageiro_id>/perfil/", views.perfil_view, name="perfil"),
    path("passageiro/<int:passageiro_id>/perfil/meus-dados/", views.meus_dados_view, name="meus_dados"),
    path("passageiro/<int:passageiro_id>/perfil/enderecos/", views.enderecos_view, name="enderecos"),
    path("passageiro/<int:passageiro_id>/perfil/historico/", views.historico_view, name="historico"),
    path("passageiro/<int:passageiro_id>/perfil/configuracoes/", views.configuracoes_view, name="configuracoes"),
    path("passageiro/<int:passageiro_id>/perfil/ajuda/", views.ajuda_view, name="ajuda"),
    path("passageiro/<int:passageiro_id>/rota/", views.rota_view, name="rota"),
    path("passageiro/<int:passageiro_id>/notificacoes/", views.notificacoes_view, name="notificacoes"),
    path("passageiro/<int:passageiro_id>/ida-volta/", views.ida_volta_view, name="ida_volta"),
]
