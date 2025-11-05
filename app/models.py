from typing import Any
from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    nome_do_pai = models.CharField(max_length=100, verbose_name="Nome do pai" )
    nome_da_mae = models.CharField(max_length=100, verbose_name="Noma da mãe")
    cpf = models.CharField(max_length=11, unique = True,  verbose_name="CPF")
    data_nasc = models.DateField(verbose_name="Data de nascimento")
    email = models.EmailField(verbose_name="Email")
    cidade = models.ForeignKey(Cidades, on_delete=models.CASCADE, verbose_name="Cidade da pessoa")
    ocupacao = models.ForeignKey(Ocupacao, on_delete=models.CASCADE, verbose_name="Ocupação da pessoa")

    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = "Pessoa"
        verbose_name_plural = 'Pessoas'

class Cidade(models.Model):
    nome = models.CharField(max_length=50, verbose_name="Nome da cidade")
    uf = models.CharField(max_length=2, verbose_name="UF")

    def __str__(self):
        return f"{self.nome} - {self.uf}"

    class Meta:
        verbose_name = "Cidade"
        verbose_name_plural = "Cidades"

class Ocupacao(models.Model):
    nome = models.CharField(max_length=50, verbose_name="Nome da ocupação")

    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = "Ocupacao"
        verbose_name_plural = 'Ocupacoes'