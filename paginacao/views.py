from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ConfiguracaoMemoriaForm
from .services import SimuladorPaginacao


def index(request):
    """Controla o formulário de entrada e limpa simulações antigas."""
    if request.method == "POST":
        form = ConfiguracaoMemoriaForm(request.POST)
        
        if form.is_valid():
            request.session["memoria_logica"] = form.cleaned_data["memoria_logica"]
            request.session["memoria_fisica"] = form.cleaned_data["memoria_fisica"]
            request.session["tamanho_pagina"] = form.cleaned_data["tamanho_pagina"]
            
            # Garante que uma nova configuração gerará uma nova tabela limpa
            if "tabela_paginas" in request.session:
                del request.session["tabela_paginas"]
                
            return redirect("simulacao")
    else:
        form = ConfiguracaoMemoriaForm()

    return render(request, "paginacao/index.html", {"form": form})


def simulacao(request):
    """Instancia o simulador resgatando o estado salvo na sessão para evitar mutações de dados."""
    memoria_logica = request.session.get("memoria_logica")
    memoria_fisica = request.session.get("memoria_fisica")
    tamanho_pagina = request.session.get("tamanho_pagina")
    tabela_paginas_salva = request.session.get("tabela_paginas")

    if not all([memoria_logica, memoria_fisica, tamanho_pagina]):
        return redirect("index")

    try:
        # Recupera a simulação mantendo a tabela constante
        simulador = SimuladorPaginacao(
            memoria_logica, 
            memoria_fisica, 
            tamanho_pagina, 
            tabela_paginas=tabela_paginas_salva
        )
        
        # Salva o mapa inicial na sessão se for a primeira execução
        if not tabela_paginas_salva:
            request.session["tabela_paginas"] = simulador.tabela_paginas
            
    except ValueError as e:
        messages.error(request, str(e))
        return redirect("index")

    context = {
        "memoria_logica": memoria_logica,
        "memoria_fisica": memoria_fisica,
        "tamanho_pagina": tamanho_pagina,
        **simulador.obter_estado(),
        "traducao": None
    }

    if request.method == "POST":
        try:
            pagina = int(request.POST.get("pagina", -1))
            offset = int(request.POST.get("offset", -1))
            context["traducao"] = simulador.traduzir_endereco(pagina, offset)
        except (ValueError, TypeError) as e:
            messages.error(request, f"Erro na tradução: {str(e)}")

    return render(request, "paginacao/simulacao.html", context)