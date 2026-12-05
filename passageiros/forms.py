from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Passageiro

class CadastroPassageiroForm(UserCreationForm):
    nome = forms.CharField(max_length=150, label="Nome completo")
    cpf = forms.CharField(max_length=14, label="CPF")
    idade = forms.IntegerField(min_value=1, max_value=120, label="Idade")
    telefone = forms.CharField(max_length=20, label="Telefone")
    email = forms.EmailField(label="E-mail")
    endereco = forms.CharField(max_length=200, label="Endereço residencial")
    instituicao = forms.CharField(max_length=180, label="Escola/faculdade ou local de trabalho")
    motivo = forms.CharField(label="Motivo da utilização do transporte", widget=forms.Textarea)
    vinculo = forms.ChoiceField(choices=Passageiro.VINCULOS, label="Vínculo")
    documento = forms.FileField(required=False, label="Documento comprobatório (PDF ou imagem)")

    class Meta:
        model = User
        fields = ["username", "email"]
        labels = {"username":"Nome de usuário", "password1":"Senha", "password2":"Confirme a senha"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "campo"
        self.order_fields(["username", "nome", "cpf", "idade", "telefone", "email", "endereco", "instituicao", "motivo", "vinculo", "documento", "password1", "password2"])

    def clean_cpf(self):
        cpf = self.cleaned_data.get("cpf", "").strip()
        if Passageiro.objects.filter(cpf=cpf).exists():
            raise forms.ValidationError("Já existe um cadastro com esse CPF.")
        return cpf

    def clean_documento(self):
        arquivo = self.cleaned_data.get("documento")
        if arquivo:
            extensao = arquivo.name.lower().rsplit(".", 1)[-1]
            if extensao not in ["pdf", "jpg", "jpeg", "png"]:
                raise forms.ValidationError("Envie um arquivo PDF, JPG ou PNG.")
            if arquivo.size > 5 * 1024 * 1024:
                raise forms.ValidationError("O arquivo deve ter no máximo 5 MB.")
        return arquivo

    def save(self, commit=True):
        usuario = super().save(commit=False)
        usuario.email = self.cleaned_data["email"]
        usuario.first_name = self.cleaned_data["nome"]
        if commit:
            usuario.save()
            Passageiro.objects.create(
                usuario=usuario,
                nome=self.cleaned_data["nome"],
                cpf=self.cleaned_data["cpf"],
                idade=self.cleaned_data["idade"],
                telefone=self.cleaned_data["telefone"],
                email=self.cleaned_data["email"],
                endereco=self.cleaned_data["endereco"],
                instituicao=self.cleaned_data["instituicao"],
                motivo=self.cleaned_data["motivo"],
                vinculo=self.cleaned_data["vinculo"],
                documento=self.cleaned_data.get("documento"),
                situacao="pendente",
            )
        return usuario

class LoginPassageiroForm(forms.Form):
    username = forms.CharField(label="Usuário")
    password = forms.CharField(label="Senha", widget=forms.PasswordInput)
