from datetime import date
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse, Http404
from django.urls import reverse
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.utils import timezone
from passageiros.models import Passageiro, Frequencia, Notificacao
from .models import Motorista, Onibus, Rota, ContratoMotorista, DeclaracaoAusencia, AvisoTransporte
from .forms import MotoristaForm, OnibusForm, RotaForm, ContratoForm, DeclaracaoForm, AvisoForm, PassageiroGestaoForm

@staff_member_required(login_url="secretaria:login")
def painel_view(request):
    contexto = {
        "titulo": "Painel da secretaria",
        "pendentes": Passageiro.objects.filter(situacao="pendente").count(),
        "passageiros": Passageiro.objects.count(),
        "motoristas": Motorista.objects.count(),
        "onibus": Onibus.objects.count(),
        "rotas": Rota.objects.count(),
        "contratos_vencendo": ContratoMotorista.objects.filter(fim__lte=timezone.localdate()).count(),
        "ultimos_pendentes": Passageiro.objects.filter(situacao="pendente").order_by("nome")[:5],
    }
    return render(request, "secretaria/painel.html", contexto)

@staff_member_required(login_url="secretaria:login")
def passageiros_lista(request):
    busca = request.GET.get("q", "")
    situacao = request.GET.get("situacao", "")
    lista = Passageiro.objects.all()
    if busca:
        lista = lista.filter(Q(nome__icontains=busca) | Q(cpf__icontains=busca))
    if situacao in ["pendente", "aprovado", "rejeitado"]:
        lista = lista.filter(situacao=situacao)
    return render(request, "secretaria/passageiros.html", {"titulo":"Passageiros", "lista":lista, "q":busca, "situacao":situacao})

@staff_member_required(login_url="secretaria:login")
def avaliar_passageiro(request, passageiro_id, situacao):
    passageiro = get_object_or_404(Passageiro, pk=passageiro_id)
    if request.method == "POST" and situacao in ["aprovado", "rejeitado"]:
        passageiro.situacao = situacao
        passageiro.save()
        messages.success(request, f"Cadastro de {passageiro.nome} atualizado para {passageiro.get_situacao_display().lower()}.")
    return redirect("secretaria:passageiros")

from datetime import date
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse, Http404
from django.urls import reverse
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.utils import timezone
from passageiros.models import Passageiro, Frequencia, Notificacao
from .models import Motorista, Onibus, Rota, ContratoMotorista, DeclaracaoAusencia, AvisoTransporte
from .forms import MotoristaForm, OnibusForm, RotaForm, ContratoForm, DeclaracaoForm, AvisoForm, PassageiroGestaoForm

@staff_member_required(login_url="secretaria:login")
def painel_view(request):
    contexto = {
        "titulo": "Painel da secretaria",
        "pendentes": Passageiro.objects.filter(situacao="pendente").count(),
        "passageiros": Passageiro.objects.count(),
        "motoristas": Motorista.objects.count(),
        "onibus": Onibus.objects.count(),
        "rotas": Rota.objects.count(),
        "contratos_vencendo": ContratoMotorista.objects.filter(fim__lte=timezone.localdate()).count(),
        "ultimos_pendentes": Passageiro.objects.filter(situacao="pendente").order_by("nome")[:5],
    }
    return render(request, "secretaria/painel.html", contexto)

@staff_member_required(login_url="secretaria:login")
def passageiros_lista(request):
    busca = request.GET.get("q", "")
    situacao = request.GET.get("situacao", "")
    lista = Passageiro.objects.all()
    if busca:
        lista = lista.filter(Q(nome__icontains=busca) | Q(cpf__icontains=busca))
    if situacao in ["pendente", "aprovado", "rejeitado"]:
        lista = lista.filter(situacao=situacao)
    return render(request, "secretaria/passageiros.html", {"titulo":"Passageiros", "lista":lista, "q":busca, "situacao":situacao})

@staff_member_required(login_url="secretaria:login")
def avaliar_passageiro(request, passageiro_id, situacao):
    passageiro = get_object_or_404(Passageiro, pk=passageiro_id)
    if request.method == "POST" and situacao in ["aprovado", "rejeitado"]:
        passageiro.situacao = situacao
        passageiro.save()
        messages.success(request, f"Cadastro de {passageiro.nome} atualizado para {passageiro.get_situacao_display().lower()}.")
    return redirect("secretaria:passageiros")

def _crud(request, model, form_class, titulo, template="secretaria/form.html", instance=None):
    if request.method == "POST":
        form = form_class(request.POST, instance=instance)
        if form.is_valid():
            objeto = form.save()
            messages.success(request, f"{titulo.rstrip('s')} salvo(a) com sucesso.")
            return redirect(request.path.rsplit("editar/", 1)[0] if instance else "secretaria:"+model.__name__.lower()+"s")
    else:
        form = form_class(instance=instance)
    return render(request, template, {"titulo":titulo, "form":form, "objeto":instance})

@staff_member_required(login_url="secretaria:login")
def motorista_form(request, pk=None):
    obj = get_object_or_404(Motorista, pk=pk) if pk else None
    if request.method == "POST":
        form=MotoristaForm(request.POST,instance=obj)
        if form.is_valid():
            form.save(); messages.success(request,"Motorista salvo com sucesso."); return redirect("secretaria:motoristas")
    else: form=MotoristaForm(instance=obj)
    return render(request,"secretaria/form.html",{"titulo":"Editar motorista" if obj else "Cadastrar motorista","form":form,"objeto":obj})

@staff_member_required(login_url="secretaria:login")
def motoristas_lista(request):
    q=request.GET.get("q","")
    lista=Motorista.objects.filter(nome__icontains=q) if q else Motorista.objects.all()
    return render(request,"secretaria/lista.html",{"titulo":"Motoristas","lista":lista,"tipo":"motoristas","q":q})

@staff_member_required(login_url="secretaria:login")
def onibus_form(request,pk=None):
    obj=get_object_or_404(Onibus,pk=pk) if pk else None
    if request.method=="POST":
        form=OnibusForm(request.POST,instance=obj)
        if form.is_valid():
            form.save(); messages.success(request,"Ônibus atualizado com sucesso."); return redirect("secretaria:onibus")
    else: form=OnibusForm(instance=obj)
    return render(request,"secretaria/form.html",{"titulo":"Gerenciar ônibus" if obj else "Cadastrar ônibus","form":form,"objeto":obj})

@staff_member_required(login_url="secretaria:login")
def onibus_lista(request):
    lista=Onibus.objects.select_related("motorista","rota").all()
    return render(request,"secretaria/lista.html",{"titulo":"Ônibus e veículos","lista":lista,"tipo":"onibus"})

@staff_member_required(login_url="secretaria:login")
def rota_form(request,pk=None):
    obj=get_object_or_404(Rota,pk=pk) if pk else None
    if request.method=="POST":
        form=RotaForm(request.POST,instance=obj)
        if form.is_valid():
            form.save(); messages.success(request,"Rota salva com sucesso."); return redirect("secretaria:rotas")
    else: form=RotaForm(instance=obj)
    return render(request,"secretaria/form.html",{"titulo":"Editar rota" if obj else "Cadastrar rota","form":form,"objeto":obj})

@staff_member_required(login_url="secretaria:login")
def rotas_lista(request):
    return render(request,"secretaria/lista.html",{"titulo":"Rotas","lista":Rota.objects.all(),"tipo":"rotas"})

@staff_member_required(login_url="secretaria:login")
def contrato_form(request,pk=None):
    obj=get_object_or_404(ContratoMotorista,pk=pk) if pk else None
    if request.method=="POST":
        form=ContratoForm(request.POST,instance=obj)
        if form.is_valid():
            form.save(); messages.success(request,"Contrato cadastrado/renovado."); return redirect("secretaria:contratos")
    else: form=ContratoForm(instance=obj)
    return render(request,"secretaria/form.html",{"titulo":"Renovar/editar contrato" if obj else "Novo contrato de motorista","form":form,"objeto":obj})

@staff_member_required(login_url="secretaria:login")
def contratos_lista(request):
    return render(request,"secretaria/lista.html",{"titulo":"Contratos de motoristas","lista":ContratoMotorista.objects.select_related("motorista").all(),"tipo":"contratos"})

@staff_member_required(login_url="secretaria:login")
def declaracao_form(request):
    if request.method=="POST":
        form=DeclaracaoForm(request.POST)
        if form.is_valid():
            obj=form.save(); messages.success(request,"Declaração registrada. Abra a declaração para imprimir."); return redirect("secretaria:declaracao_imprimir",pk=obj.pk)
    else: form=DeclaracaoForm()
    return render(request,"secretaria/form.html",{"titulo":"Emitir declaração de ausência de transporte","form":form})

@staff_member_required(login_url="secretaria:login")
def declaracoes_lista(request):
    return render(request,"secretaria/lista.html",{"titulo":"Declarações emitidas","lista":DeclaracaoAusencia.objects.select_related("onibus").all(),"tipo":"declaracoes"})

@staff_member_required(login_url="secretaria:login")
def declaracao_imprimir(request,pk):
    obj=get_object_or_404(DeclaracaoAusencia,pk=pk)
    return render(request,"secretaria/declaracao.html",{"objeto":obj})

@staff_member_required(login_url="secretaria:login")
def aviso_form(request):
    if request.method=="POST":
        form=AvisoForm(request.POST)
        if form.is_valid():
            aviso = form.save()
            if not aviso.transporte_ativo:
                confirmados = Frequencia.objects.filter(data=aviso.data).select_related("passageiro").values_list("passageiro_id", flat=True).distinct()
                for passageiro in Passageiro.objects.filter(id__in=confirmados):
                    Notificacao.objects.create(
                        passageiro=passageiro,
                        tipo="alerta",
                        titulo=aviso.titulo,
                        mensagem=aviso.mensagem,
                    )
            messages.success(request,"Aviso publicado e passageiros confirmados notificados."); return redirect("secretaria:avisos")
    else: form=AvisoForm()
    return render(request,"secretaria/form.html",{"titulo":"Publicar aviso de transporte","form":form})

@staff_member_required(login_url="secretaria:login")
def avisos_lista(request):
    return render(request,"secretaria/lista.html",{"titulo":"Avisos do transporte","lista":AvisoTransporte.objects.all(),"tipo":"avisos"})

@staff_member_required(login_url="secretaria:login")
def excluir(request,tipo,pk):
    modelos={"passageiros":Passageiro,"motoristas":Motorista,"onibus":Onibus,"rotas":Rota,"contratos":ContratoMotorista,"avisos":AvisoTransporte,"declaracoes":DeclaracaoAusencia}
    model=modelos.get(tipo)
    if not model: return redirect("secretaria:painel")
    obj=get_object_or_404(model,pk=pk)
    if request.method=="POST":
        try:
            obj.delete()
            messages.success(request,"Registro excluído com sucesso.")
        except ProtectedError:
            messages.error(request,"Este registro está relacionado a outros dados e não pode ser excluído.")
        return redirect("secretaria:"+tipo)
    return render(request,"secretaria/confirmar_exclusao.html",{"titulo":"Confirmar exclusão","objeto":obj,"tipo":tipo})

@staff_member_required(login_url="secretaria:login")
def lista_diaria(request):
    try:
        dia = date.fromisoformat(request.GET.get("data", ""))
    except (TypeError, ValueError):
        dia = timezone.localdate()
    ida = Frequencia.objects.filter(data=dia, tipo="ida", passageiro__situacao="aprovado").select_related("passageiro")
    volta = Frequencia.objects.filter(data=dia, tipo="volta", passageiro__situacao="aprovado").select_related("passageiro")
    return render(request, "secretaria/lista_diaria.html", {"titulo":"Lista diária de passageiros", "dia":dia.isoformat(), "ida":ida, "volta":volta})

@staff_member_required(login_url="secretaria:login")
def passageiro_editar(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, pk=passageiro_id)
    if request.method == "POST":
        form = PassageiroGestaoForm(request.POST, instance=passageiro)
        if form.is_valid():
            form.save()
            messages.success(request, "Situação e ônibus do passageiro atualizados.")
            return redirect("secretaria:passageiros")
    else:
        form = PassageiroGestaoForm(instance=passageiro)
    return render(request, "secretaria/form.html", {"titulo":"Aprovação e associação ao ônibus", "form":form, "objeto":passageiro})

@staff_member_required(login_url="secretaria:login")
def documento_passageiro(request, passageiro_id):
    passageiro = get_object_or_404(Passageiro, pk=passageiro_id)
    if not passageiro.documento:
        raise Http404("Documento não encontrado.")
    return FileResponse(passageiro.documento.open("rb"), as_attachment=False, filename=passageiro.documento.name.split("/")[-1])
