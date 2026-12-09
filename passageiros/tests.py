from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Passageiro

class CadastroPassageiroTests(TestCase):
    def test_cadastro_publico_cria_conta_pendente(self):
        resposta = self.client.post(reverse("passageiros:cadastro"), {
            "username":"aluna_teste", "nome":"Aluna Teste", "cpf":"111.222.333-44",
            "idade":"19", "telefone":"84999990000", "email":"aluna@example.com",
            "endereco":"Rua A, 10", "instituicao":"IFRN", "motivo":"Estudo",
            "vinculo":"estudante", "password1":"SenhaForte2026!", "password2":"SenhaForte2026!",
        })
        self.assertRedirects(resposta, reverse("passageiros:login"))
        passageiro = Passageiro.objects.get(cpf="111.222.333-44")
        self.assertEqual(passageiro.situacao, "pendente")
        self.assertEqual(passageiro.usuario.username, "aluna_teste")

class AcessoPassageiroTests(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(username="passageiro", password="SenhaForte2026!")
        self.passageiro = Passageiro.objects.create(
            usuario=self.usuario, nome="Passageiro", cpf="222.222.222-22",
            idade=18, telefone="84999990000", endereco="Rua A", instituicao="IFRN",
            situacao="aprovado",
        )

    def test_passageiro_autenticado_acessa_propria_area(self):
        self.client.force_login(self.usuario)
        resposta = self.client.get(reverse("passageiros:inicio", args=[self.passageiro.id]))
        self.assertEqual(resposta.status_code, 200)

    def test_passageiro_nao_acessa_perfil_de_outra_pessoa(self):
        outro_usuario = User.objects.create_user(username="outro", password="SenhaForte2026!")
        outro = Passageiro.objects.create(
            usuario=outro_usuario, nome="Outro", cpf="333.333.333-33",
            idade=18, telefone="84999990001", endereco="Rua B", situacao="aprovado",
        )
        self.client.force_login(self.usuario)
        resposta = self.client.get(reverse("passageiros:inicio", args=[outro.id]))
        self.assertRedirects(resposta, reverse("passageiros:inicio", args=[self.passageiro.id]))
