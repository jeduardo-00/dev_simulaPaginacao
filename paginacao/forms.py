from django import forms


class ConfiguracaoMemoriaForm(
    forms.Form
):

    memoria_logica = forms.IntegerField(
        label="Memória Lógica (KB)",
        min_value=1
    )

    memoria_fisica = forms.IntegerField(
        label="Memória Física (KB)",
        min_value=1
    )

    tamanho_pagina = forms.IntegerField(
        label="Tamanho da Página (KB)",
        min_value=1
    )