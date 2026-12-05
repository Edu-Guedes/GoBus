from django import forms
from .models import Motorista, Rota, Onibus, ContratoMotorista, DeclaracaoAusencia, AvisoTransporte

class EstiloForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "campo"

class MotoristaForm(EstiloForm):
    class Meta:
        model = Motorista
        fields = ["nome", "cpf", "telefone", "cnh", "validade_cnh", "ativo"]
        widgets = {"validade_cnh": forms.DateInput(attrs={"type": "date"})}

class RotaForm(EstiloForm):
    class Meta:
        model = Rota
        fields = ["nome", "municipio_origem", "municipio_destino", "pontos", "ativa"]

class OnibusForm(EstiloForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        motorista_atual = self.instance.motorista_id
        rota_atual = self.instance.rota_id
        self.fields["motorista"].queryset = Motorista.objects.filter(ativo=True) | Motorista.objects.filter(pk=motorista_atual) if motorista_atual else Motorista.objects.filter(ativo=True)
        self.fields["rota"].queryset = Rota.objects.filter(ativa=True) | Rota.objects.filter(pk=rota_atual) if rota_atual else Rota.objects.filter(ativa=True)
    class Meta:
        model = Onibus
        fields = ["codigo", "prefeitura", "placa", "capacidade", "motorista", "rota", "disponivel", "observacao"]

class ContratoForm(EstiloForm):
    def clean(self):
        dados = super().clean()
        inicio = dados.get("inicio")
        fim = dados.get("fim")
        if inicio and fim and fim < inicio:
            self.add_error("fim", "A data final deve ser igual ou posterior à data inicial.")
        return dados
    class Meta:
        model = ContratoMotorista
        fields = ["motorista", "numero", "inicio", "fim", "observacao"]
        widgets = {"inicio": forms.DateInput(attrs={"type": "date"}), "fim": forms.DateInput(attrs={"type": "date"})}

class DeclaracaoForm(EstiloForm):
    class Meta:
        model = DeclaracaoAusencia
        fields = ["aviso", "onibus", "municipio"]
        labels = {"aviso": "Registro de transporte não realizado", "municipio": "Município emissor"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import AvisoTransporte
        self.fields["aviso"].queryset = AvisoTransporte.objects.filter(transporte_ativo=False)

    def save(self, commit=True):
        objeto = super().save(commit=False)
        objeto.data = objeto.aviso.data
        objeto.motivo = objeto.aviso.mensagem
        if commit:
            objeto.save()
        return objeto

class AvisoForm(EstiloForm):
    class Meta:
        model = AvisoTransporte
        fields = ["titulo", "mensagem", "data", "transporte_ativo"]
        widgets = {"data": forms.DateInput(attrs={"type": "date"})}

from passageiros.models import Passageiro
class PassageiroGestaoForm(EstiloForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Onibus
        atual = self.instance.onibus_id
        self.fields["onibus"].queryset = Onibus.objects.filter(disponivel=True) | Onibus.objects.filter(pk=atual) if atual else Onibus.objects.filter(disponivel=True)
    class Meta:
        model = Passageiro
        fields = ["situacao", "onibus"]
