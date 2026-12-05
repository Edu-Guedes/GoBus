from django.db import models
from django.utils import timezone

class Motorista(models.Model):
    nome = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    cnh = models.CharField(max_length=30)
    validade_cnh = models.DateField()
    ativo = models.BooleanField(default=True)
    def __str__(self):
        return self.nome
    class Meta:
        ordering = ["nome"]

class Rota(models.Model):
    nome = models.CharField(max_length=100)
    municipio_origem = models.CharField(max_length=100)
    municipio_destino = models.CharField(max_length=100)
    pontos = models.TextField(help_text="Informe os pontos/paradas, um por linha.")
    ativa = models.BooleanField(default=True)
    def __str__(self):
        return f"{self.nome} ({self.municipio_origem} → {self.municipio_destino})"
    class Meta:
        ordering = ["nome"]

class Onibus(models.Model):
    codigo = models.CharField(max_length=30, unique=True)
    prefeitura = models.CharField(max_length=120)
    placa = models.CharField(max_length=10, blank=True)
    capacidade = models.PositiveIntegerField(default=40)
    motorista = models.ForeignKey(Motorista, on_delete=models.SET_NULL, null=True, blank=True, related_name="onibus")
    rota = models.ForeignKey(Rota, on_delete=models.SET_NULL, null=True, blank=True, related_name="onibus")
    disponivel = models.BooleanField(default=True)
    observacao = models.TextField(blank=True)
    def __str__(self):
        return f"Ônibus {self.codigo} · {self.prefeitura}"
    class Meta:
        ordering = ["codigo"]

class ContratoMotorista(models.Model):
    motorista = models.ForeignKey(Motorista, on_delete=models.CASCADE, related_name="contratos")
    numero = models.CharField(max_length=40)
    inicio = models.DateField()
    fim = models.DateField()
    observacao = models.TextField(blank=True)
    class Meta:
        ordering = ["-fim"]
    def __str__(self):
        return f"{self.numero} · {self.motorista}"

class DeclaracaoAusencia(models.Model):
    aviso = models.ForeignKey("AvisoTransporte", on_delete=models.PROTECT, related_name="declaracoes")
    onibus = models.ForeignKey(Onibus, on_delete=models.SET_NULL, null=True, blank=True)
    data = models.DateField()
    motivo = models.TextField()
    municipio = models.CharField(max_length=100)
    emitida_em = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f"Declaração de ausência · {self.data:%d/%m/%Y}"
    class Meta:
        ordering = ["-data"]

class AvisoTransporte(models.Model):
    titulo = models.CharField(max_length=120)
    mensagem = models.TextField()
    data = models.DateField(default=timezone.localdate)
    transporte_ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(default=timezone.now)
    class Meta:
        ordering = ["-data", "-criado_em"]
    def __str__(self):
        return self.titulo
