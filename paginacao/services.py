import math
import random
from typing import Dict, Any, Optional


class SimuladorPaginacao:
    """
    Serviço que encapsula as regras matemáticas e o estado da simulação
    de mapeamento entre memória lógica e física.
    """

    def __init__(self, memoria_logica: int, memoria_fisica: int, tamanho_pagina: int, tabela_paginas: Optional[Dict[Any, int]] = None):
        self.memoria_logica = memoria_logica
        self.memoria_fisica = memoria_fisica
        self.tamanho_pagina = tamanho_pagina

        self.quantidade_paginas = self.memoria_logica // self.tamanho_pagina
        self.quantidade_quadros = self.memoria_fisica // self.tamanho_pagina

        if self.quantidade_paginas <= 0 or self.quantidade_quadros <= 0:
            raise ValueError("Configuração gera zero páginas ou quadros.")

        self.bits_pagina = math.ceil(math.log2(self.quantidade_paginas)) if self.quantidade_paginas > 1 else 1
        self.bits_offset = math.ceil(math.log2(self.tamanho_pagina * 1024))

        # CORREÇÃO DO BUG 1: Preserva a tabela se ela já foi criada nesta sessão
        if tabela_paginas is not None:
            self.tabela_paginas = {int(k): int(v) for k, v in tabela_paginas.items()}
        else:
            self.tabela_paginas = self._gerar_tabela_paginas()

        self.paginas_binario = self._gerar_representacao_binaria()

    def _gerar_tabela_paginas(self) -> Dict[int, int]:
        quadros_disponiveis = list(range(self.quantidade_quadros))
        random.shuffle(quadros_disponiveis)
        return {pagina: quadros_disponiveis[pagina] for pagina in range(self.quantidade_paginas)}

    def _gerar_representacao_binaria(self) -> Dict[int, str]:
        return {pagina: format(pagina, f'0{self.bits_pagina}b') for pagina in range(self.quantidade_paginas)}

    def obter_estado(self) -> Dict[str, Any]:
        return {
            "quantidade_paginas": self.quantidade_paginas,
            "quantidade_quadros": self.quantidade_quadros,
            "bits_pagina": self.bits_pagina,
            "bits_offset": self.bits_offset,
            "tabela_paginas": self.tabela_paginas,
            "paginas_binario": self.paginas_binario
        }

    def traduzir_endereco(self, pagina: int, offset: int) -> Dict[str, Any]:
        if pagina not in self.tabela_paginas:
            raise ValueError("Página informada não existe na tabela de páginas.")

        quadro = self.tabela_paginas[pagina]
        pagina_bin = format(pagina, f'0{self.bits_pagina}b')
        quadro_bin = format(quadro, f'0{self.bits_pagina}b')
        offset_bin = format(offset, f'0{self.bits_offset}b')

        return {
            "pagina": pagina,
            "quadro": quadro,
            "offset": offset,
            "endereco_logico": f"{pagina_bin} | {offset_bin}",
            "endereco_fisico": f"{quadro_bin} | {offset_bin}"
        }