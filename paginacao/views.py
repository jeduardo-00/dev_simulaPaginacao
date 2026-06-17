from django.shortcuts import (
    render,
    redirect
)

from .forms import (
    ConfiguracaoMemoriaForm
)

from .services import (
    gerar_simulacao,
    traduzir_endereco
)


def index(request):

    if request.method == "POST":

        form = ConfiguracaoMemoriaForm(
            request.POST
        )

        if form.is_valid():

            request.session[
                "memoria_logica"
            ] = form.cleaned_data[
                "memoria_logica"
            ]

            request.session[
                "memoria_fisica"
            ] = form.cleaned_data[
                "memoria_fisica"
            ]

            request.session[
                "tamanho_pagina"
            ] = form.cleaned_data[
                "tamanho_pagina"
            ]

            return redirect(
                "simulacao"
            )

    else:
        form = (
            ConfiguracaoMemoriaForm()
        )

    return render(
        request,
        "paginacao/index.html",
        {"form": form}
    )


def simulacao(request):

    memoria_logica = (
        request.session.get(
            "memoria_logica"
        )
    )

    memoria_fisica = (
        request.session.get(
            "memoria_fisica"
        )
    )

    tamanho_pagina = (
        request.session.get(
            "tamanho_pagina"
        )
    )

    resultado = gerar_simulacao(
        memoria_logica,
        memoria_fisica,
        tamanho_pagina
    )

    traducao = None

    if request.method == "POST":

        pagina = int(
            request.POST.get(
                "pagina"
            )
        )

        offset = int(
            request.POST.get(
                "offset"
            )
        )

        traducao = traduzir_endereco(
            pagina,
            offset,
            resultado[
                "tabela_paginas"
            ],
            resultado[
                "bits_pagina"
            ],
            resultado[
                "bits_offset"
            ]
        )

    context = {

        "memoria_logica":
            memoria_logica,

        "memoria_fisica":
            memoria_fisica,

        "tamanho_pagina":
            tamanho_pagina,

        **resultado,

        "traducao":
            traducao
    }

    return render(
        request,
        "paginacao/simulacao.html",
        context
    )