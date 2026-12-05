from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import AvisoTransporte, DeclaracaoAusencia
from .forms import DeclaracaoForm

class AcessoSecretariaTests(TestCase):
    def test_usuario_comum_nao_entra_na_secretaria(self):
        User.objects.create_user(username="comum", password="SenhaForte2026!")
        resposta = self.client.post(reverse("secretaria:login"), {
            "username":"comum", "password":"SenhaForte2026!"
        })
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "sem acesso à secretaria")

    def test_conta_staff_acessa_painel(self):
        staff = User.objects.create_user(username="secretaria", password="SenhaForte2026!", is_staff=True)
        resposta = self.client.post(reverse("secretaria:login"), {
            "username":"secretaria", "password":"SenhaForte2026!"
        })
        self.assertRedirects(resposta, reverse("secretaria:painel"))
        self.assertTrue("_auth_user_id" in self.client.session)

class DeclaracaoTests(TestCase):
    def test_declaracao_requer_aviso_de_transporte_nao_realizado(self):
        aviso = AvisoTransporte.objects.create(
            titulo="Ônibus indisponível", mensagem="Veículo em manutenção.",
            data="2026-12-02", transporte_ativo=False,
        )
        form = DeclaracaoForm(data={"aviso":aviso.id, "municipio":"Pau dos Ferros"})
        self.assertTrue(form.is_valid(), form.errors)
        declaracao = form.save()
        self.assertEqual(declaracao.data, aviso.data)
        self.assertEqual(declaracao.motivo, aviso.mensagem)
        self.assertEqual(DeclaracaoAusencia.objects.count(), 1)
