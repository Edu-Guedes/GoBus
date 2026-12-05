"""Views do passageiro (uma por tela). O passageiro vem do id na URL."""
from datetime import date, timedelta

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from urllib.parse import urlencode

from .models import Frequencia, Passageiro


def _converter_data(texto):
    """Converte 'AAAA-MM-DD' em data. Se for inválido, usa hoje."""
    try:
        return date.fromisoformat(texto)
    except (TypeError, ValueError):
        return timezone.localdate()


# ---------- INÍCIO ----------
"""Views do passageiro (uma por tela). O passageiro vem do id na URL."""
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import Frequencia, Passageiro


# ---------- INÍCIO (inclui marcar ida e volta) ----------
def inicio_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    hoje = timezone.localdate()

    # Clicou em Confirmar ou Cancelar (ida/volta de hoje)
    if request.method == "POST" and passageiro.situacao == "aprovado":
        tipo = request.POST.get("tipo")
        acao = request.POST.get("acao")

        if tipo in ("ida", "volta"):
            if acao == "confirmar":
                Frequencia.objects.get_or_create(
                    passageiro=passageiro, data=hoje, tipo=tipo,
                    defaults={
                        "origem": passageiro.endereco if tipo == "ida" else passageiro.instituicao,
                        "destino": passageiro.instituicao if tipo == "ida" else passageiro.endereco,
                    },
                )
            elif acao == "cancelar":
                Frequencia.objects.filter(passageiro=passageiro, data=hoje, tipo=tipo).delete()

        return redirect("passageiros:inicio", passageiro_id=passageiro.id)

    marcados = passageiro.frequencias.filter(data=hoje)
    if passageiro.situacao != "aprovado" and request.method == "POST":
        messages.warning(request, "A frequência ficará disponível após a aprovação do cadastro.")
    contexto = {
        "aba": "inicio",
        "kicker": "BEM-VINDO",
        "titulo": f"Olá, {passageiro.nome}! 👋",
        "passageiro": passageiro,
        "marcados": marcados,
        "ida_ok": marcados.filter(tipo="ida").exists(),
        "volta_ok": marcados.filter(tipo="volta").exists(),
    }
    return render(request, "passageiros/inicio.html", contexto)


# ---------- IDA E VOLTA ----------
def ida_volta_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)

    # Clicou em Confirmar ou Cancelar
    if request.method == "POST":
        dia = _converter_data(request.POST.get("data"))
        tipo = request.POST.get("tipo")
        acao = request.POST.get("acao")

        if tipo in ("ida", "volta"):
            if acao == "confirmar":
                Frequencia.objects.get_or_create(passageiro=passageiro, data=dia, tipo=tipo)
            elif acao == "cancelar":
                Frequencia.objects.filter(passageiro=passageiro, data=dia, tipo=tipo).delete()

        url = reverse("passageiros:ida_volta", args=[passageiro.id])
        return redirect(f"{url}?d={dia.isoformat()}")

    # Mostrar a tela: dia escolhido (?d=2026-11-03) e os 5 dias da semana
    dia = _converter_data(request.GET.get("d"))
    segunda = dia - timedelta(days=dia.weekday())
    dias = [segunda + timedelta(days=i) for i in range(5)]

    contexto = {
        "aba": "ida_volta",
        "titulo": "Ida e Volta (Diária)",
        "voltar": "passageiros:inicio",
        "passageiro": passageiro,
        "dia": dia,
        "dias": dias,
        "ida_ok": passageiro.frequencias.filter(data=dia, tipo="ida").exists(),
        "volta_ok": passageiro.frequencias.filter(data=dia, tipo="volta").exists(),
    }
    return render(request, "passageiros/ida_volta.html", contexto)


# ---------- PERFIL ----------
def perfil_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    contexto = {"aba": "perfil", "passageiro": passageiro}
    return render(request, "passageiros/perfil.html", contexto)


def meus_dados_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    contexto = {"aba": "perfil", "titulo": "Meus dados", "voltar": "passageiros:perfil", "passageiro": passageiro}
    return render(request, "passageiros/meus_dados.html", contexto)


def enderecos_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    contexto = {"aba": "perfil", "titulo": "Endereços", "voltar": "passageiros:perfil", "passageiro": passageiro}
    return render(request, "passageiros/enderecos.html", contexto)


def historico_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    contexto = {
        "aba": "perfil",
        "titulo": "Histórico de viagens",
        "voltar": "passageiros:perfil",
        "passageiro": passageiro,
        "registros": passageiro.frequencias.all(),
    }
    return render(request, "passageiros/historico.html", contexto)


def configuracoes_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    contexto = {"aba": "perfil", "titulo": "Configurações", "voltar": "passageiros:perfil", "passageiro": passageiro}
    return render(request, "passageiros/configuracoes.html", contexto)


def ajuda_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    contexto = {"aba": "perfil", "titulo": "Ajuda e suporte", "voltar": "passageiros:perfil", "passageiro": passageiro}
    return render(request, "passageiros/ajuda.html", contexto)


# ---------- ROTAS (mapa) ----------
# Trocar pelos endereços reais da linha (ou, no futuro, buscar de um model Rota).
ROTA_ORIGEM = "Praça da Sé, São Paulo - SP"
ROTA_DESTINO = "Avenida Paulista, 1578, São Paulo - SP"


def rota_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    onibus = passageiro.onibus
    rota = onibus.rota if onibus else None
    mapa_url = ""
    mapa_externo = ""
    if rota:
        from urllib.parse import urlencode
        mapa_url = "https://maps.google.com/maps?" + urlencode({"saddr": rota.municipio_origem, "daddr": rota.municipio_destino, "output":"embed", "hl":"pt-BR"})
        mapa_externo = "https://www.google.com/maps/dir/?" + urlencode({"api":1, "origin":rota.municipio_origem, "destination":rota.municipio_destino})
    contexto = {
        "aba":"rotas", "titulo":"Minha rota", "voltar":"passageiros:inicio",
        "centralizar":True, "passageiro":passageiro, "onibus":onibus, "rota":rota,
        "mapa_url":mapa_url, "mapa_externo":mapa_externo,
    }
    return render(request, "passageiros/rota.html", contexto)


# ---------- NOTIFICAÇÕES ----------
FILTROS_NOTIFICACAO = {
    "todas": None,                    # sem filtro
    "avisos": ("aviso", "info"),
    "alertas": ("alerta",),
}


def notificacoes_view(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)

    # Aba escolhida (?tipo=avisos). Se vier algo inválido, mostra todas.
    filtro = request.GET.get("tipo", "todas")
    if filtro not in FILTROS_NOTIFICACAO:
        filtro = "todas"

    notificacoes = passageiro.notificacoes.all()
    if FILTROS_NOTIFICACAO[filtro]:
        notificacoes = notificacoes.filter(tipo__in=FILTROS_NOTIFICACAO[filtro])

    contexto = {
        "aba": "notificacoes",
        "titulo": "Notificações",
        "voltar": "passageiros:inicio",
        "centralizar": True,
        "passageiro": passageiro,
        "filtro": filtro,
        "notificacoes": notificacoes,
    }
    return render(request, "passageiros/notificacoes.html", contexto)



# ---------- AUTENTICAÇÃO E CADASTRO ----------
from functools import wraps
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from .forms import CadastroPassageiroForm

def cadastro_view(request):
    if request.method == "POST":
        form = CadastroPassageiroForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Solicitação enviada! A secretaria analisará seus dados antes de aprovar o acesso ao transporte.")
            return redirect("passageiros:login")
    else:
        form = CadastroPassageiroForm()
    return render(request, "passageiros/cadastro.html", {"form": form, "titulo": "Criar conta"})

def login_view(request):
    erro = ""
    if request.method == "POST":
        usuario = authenticate(request, username=request.POST.get("username",""), password=request.POST.get("password",""))
        if usuario is not None and usuario.is_active and hasattr(usuario, "perfil_passageiro"):
            login(request, usuario)
            return redirect("passageiros:inicio_conta")
        erro = "Usuário ou senha inválidos. Se você acabou de se cadastrar, aguarde a análise da secretaria."
    return render(request, "passageiros/login.html", {"erro": erro, "titulo":"Entrar como passageiro"})

@login_required
def inicio_conta_view(request):
    if request.user.is_staff:
        return redirect("secretaria:painel")
    try:
        passageiro = request.user.perfil_passageiro
    except Passageiro.DoesNotExist:
        messages.error(request, "Esta conta não possui um perfil de passageiro.")
        logout(request)
        return redirect("passageiros:login")
    return redirect("passageiros:inicio", passageiro_id=passageiro.id)

def passageiro_dono(view):
    @wraps(view)
    def _wrapped(request, passageiro_id, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("passageiros:login")
        if request.user.is_staff:
            return redirect("secretaria:painel")
        try:
            perfil = request.user.perfil_passageiro
        except Passageiro.DoesNotExist:
            return redirect("passageiros:login")
        if perfil.id != passageiro_id:
            messages.error(request, "Você só pode acessar os dados da sua própria conta.")
            return redirect("passageiros:inicio", passageiro_id=perfil.id)
        if perfil.situacao != "aprovado":
            messages.info(request, "Seu cadastro ainda está em análise. Algumas funções ficam disponíveis após a aprovação.")
        return view(request, passageiro_id, *args, **kwargs)
    return _wrapped

# Todas as telas que recebem o ID do passageiro verificam a sessão e a titularidade.
inicio_view = passageiro_dono(inicio_view)
ida_volta_view = passageiro_dono(ida_volta_view)
perfil_view = passageiro_dono(perfil_view)
meus_dados_view = passageiro_dono(meus_dados_view)
enderecos_view = passageiro_dono(enderecos_view)
historico_view = passageiro_dono(historico_view)
configuracoes_view = passageiro_dono(configuracoes_view)
ajuda_view = passageiro_dono(ajuda_view)
rota_view = passageiro_dono(rota_view)
notificacoes_view = passageiro_dono(notificacoes_view)




