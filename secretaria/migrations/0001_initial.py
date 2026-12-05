import django.db.models.deletion
import django.utils.timezone
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [("passageiros", "0003_passageiro_user_documento")]
    operations = [
        migrations.CreateModel(name="Motorista", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("nome", models.CharField(max_length=150)), ("cpf", models.CharField(max_length=14, unique=True)),
            ("telefone", models.CharField(max_length=20)), ("cnh", models.CharField(max_length=30)),
            ("validade_cnh", models.DateField()), ("ativo", models.BooleanField(default=True)),
        ], options={"ordering":["nome"]}),
        migrations.CreateModel(name="Rota", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("nome", models.CharField(max_length=100)), ("municipio_origem", models.CharField(max_length=100)),
            ("municipio_destino", models.CharField(max_length=100)), ("pontos", models.TextField(help_text="Informe os pontos/paradas, um por linha.")),
            ("ativa", models.BooleanField(default=True)),
        ], options={"ordering":["nome"]}),
        migrations.CreateModel(name="AvisoTransporte", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("titulo", models.CharField(max_length=120)), ("mensagem", models.TextField()),
            ("data", models.DateField(default=django.utils.timezone.localdate)),
            ("transporte_ativo", models.BooleanField(default=True)), ("criado_em", models.DateTimeField(default=django.utils.timezone.now)),
        ], options={"ordering":["-data","-criado_em"]}),
        migrations.CreateModel(name="Onibus", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("codigo", models.CharField(max_length=30, unique=True)), ("prefeitura", models.CharField(max_length=120)),
            ("placa", models.CharField(blank=True, max_length=10)), ("capacidade", models.PositiveIntegerField(default=40)),
            ("disponivel", models.BooleanField(default=True)), ("observacao", models.TextField(blank=True)),
            ("motorista", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="onibus", to="secretaria.motorista")),
            ("rota", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="onibus", to="secretaria.rota")),
        ], options={"ordering":["codigo"]}),
        migrations.CreateModel(name="ContratoMotorista", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("numero", models.CharField(max_length=40)), ("inicio", models.DateField()), ("fim", models.DateField()),
            ("observacao", models.TextField(blank=True)),
            ("motorista", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="contratos", to="secretaria.motorista")),
        ], options={"ordering":["-fim"]}),
        migrations.CreateModel(name="DeclaracaoAusencia", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("data", models.DateField()), ("motivo", models.TextField()), ("municipio", models.CharField(max_length=100)),
            ("emitida_em", models.DateTimeField(default=django.utils.timezone.now)),
            ("aviso", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="declaracoes", to="secretaria.avisotransporte")),
            ("onibus", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="secretaria.onibus")),
        ], options={"ordering":["-data"]}),
    ]
