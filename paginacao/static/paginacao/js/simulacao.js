document.addEventListener("DOMContentLoaded", () => {
    
    // 1. Validação do Formulário de Tradução
    const form = document.querySelector("form");
    if (form) {
        form.addEventListener("submit", function(e) {
            const pagina = parseInt(document.querySelector('[name="pagina"]').value);
            const offset = parseInt(document.querySelector('[name="offset"]').value);

            if (pagina < 0 || offset < 0) {
                alert("Os valores de página e offset devem ser positivos.");
                e.preventDefault();
            }
        });
    }

    // 2. Construção do Mapa de Memória Visual
    const logicalContainer = document.getElementById('logical-memory-container');
    const physicalContainer = document.getElementById('physical-memory-container');
    const tabelaMapeamento = document.querySelectorAll('#tabela-mapeamento tbody tr');

    if (logicalContainer && physicalContainer) {
        const mapaMemoria = {};
        tabelaMapeamento.forEach(row => {
            const pagina = parseInt(row.children[0].dataset.pagina);
            const quadro = parseInt(row.children[1].dataset.quadro);
            mapaMemoria[pagina] = quadro;
        });

        for (let p = 0; p < sysConfig.qtdPaginas; p++) {
            const block = document.createElement('div');
            block.className = 'block logical-block';
            block.innerText = `Página ${p}`;
            block.dataset.pagina = p;
            
            block.addEventListener('mouseenter', () => {
                const quadroAlvo = mapaMemoria[p];
                const quadroElement = document.querySelector(`.physical-block[data-quadro="${quadroAlvo}"]`);
                if (quadroElement) {
                    quadroElement.classList.add('highlighted');
                }
            });

            block.addEventListener('mouseleave', () => {
                document.querySelectorAll('.physical-block').forEach(el => {
                    el.classList.remove('highlighted');
                });
            });

            logicalContainer.appendChild(block);
        }

        for (let q = 0; q < sysConfig.qtdQuadros; q++) {
            const block = document.createElement('div');
            block.className = 'block physical-block';
            block.innerText = `Quadro ${q}`;
            block.dataset.quadro = q;
            
            if (!Object.values(mapaMemoria).includes(q)) {
                block.style.color = 'var(--text-muted)';
                block.style.background = '#f1f5f9';
                block.innerText += ' (Livre)';
            }

            physicalContainer.appendChild(block);
        }
    }

    // CORREÇÃO DO BUG 2: Se a seção de resultado existir na página, desliza a tela até ela
    const secaoResultado = document.getElementById("secao-resultado");
    if (secaoResultado) {
        secaoResultado.scrollIntoView({ behavior: "smooth", block: "center" });
    }
});