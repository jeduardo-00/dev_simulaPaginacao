from django import forms


class ConfiguracaoMemoriaForm(forms.Form):
    """
    Formulário responsável por capturar e validar as configurações 
    iniciais do simulador de paginação.
    """
    memoria_logica = forms.IntegerField(label="Memória Lógica (KB)", min_value=1)
    memoria_fisica = forms.IntegerField(label="Memória Física (KB)", min_value=1)
    tamanho_pagina = forms.IntegerField(label="Tamanho da Página (KB)", min_value=1)

    def clean(self):
        cleaned_data = super().clean()
        memoria_logica = cleaned_data.get("memoria_logica")
        memoria_fisica = cleaned_data.get("memoria_fisica")
        tamanho_pagina = cleaned_data.get("tamanho_pagina")

        # Validações arquiteturais de paginação
        if memoria_logica and tamanho_pagina and tamanho_pagina > memoria_logica:
            self.add_error("tamanho_pagina", "A página não pode ser maior que a memória lógica.")
            
        if memoria_fisica and tamanho_pagina and tamanho_pagina > memoria_fisica:
            self.add_error("tamanho_pagina", "A página não pode ser maior que a memória física.")

        if memoria_logica and memoria_fisica and memoria_logica > memoria_fisica:
            self.add_error("memoria_fisica", "Neste modelo estático, a memória física deve suportar todas as páginas lógicas.")

        return cleaned_data