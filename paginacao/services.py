import math
import random


def gerar_simulacao(
    memoria_logica,
    memoria_fisica,
    tamanho_pagina
):
    quantidade_paginas = (
        memoria_logica // tamanho_pagina
    )

    quantidade_quadros = (
        memoria_fisica // tamanho_pagina
    )

    if quantidade_paginas <= 0:
        raise ValueError(
            "Quantidade de páginas inválida."
        )

    if quantidade_quadros <= 0:
        raise ValueError(
            "Quantidade de quadros inválida."
        )

    if quantidade_paginas > quantidade_quadros:
        raise ValueError(
            "Memória física insuficiente para armazenar todas as páginas."
        )

    bits_pagina = math.ceil(
        math.log2(quantidade_paginas)
    )

    bits_offset = math.ceil(
        math.log2(tamanho_pagina * 1024)
    )

    quadros_disponiveis = list(
        range(quantidade_quadros)
    )

    random.shuffle(
        quadros_disponiveis
    )

    tabela_paginas = {}

    for pagina in range(
        quantidade_paginas
    ):
        tabela_paginas[pagina] = (
            quadros_disponiveis[pagina]
        )

    paginas_binario = {}

    for pagina in range(
        quantidade_paginas
    ):
        paginas_binario[pagina] = format(
            pagina,
            f'0{bits_pagina}b'
        )

    return {
        "quantidade_paginas":
            quantidade_paginas,

        "quantidade_quadros":
            quantidade_quadros,

        "bits_pagina":
            bits_pagina,

        "bits_offset":
            bits_offset,

        "tabela_paginas":
            tabela_paginas,

        "paginas_binario":
            paginas_binario
    }


def traduzir_endereco(
    pagina,
    offset,
    tabela_paginas,
    bits_pagina,
    bits_offset
):

    quadro = tabela_paginas[pagina]

    pagina_bin = format(
        pagina,
        f'0{bits_pagina}b'
    )

    quadro_bin = format(
        quadro,
        'b'
    )

    offset_bin = format(
        offset,
        f'0{bits_offset}b'
    )

    endereco_logico = (
        pagina_bin +
        " | " +
        offset_bin
    )

    endereco_fisico = (
        quadro_bin +
        " | " +
        offset_bin
    )

    return {
        "pagina": pagina,
        "quadro": quadro,
        "offset": offset,

        "endereco_logico":
            endereco_logico,

        "endereco_fisico":
            endereco_fisico
    }