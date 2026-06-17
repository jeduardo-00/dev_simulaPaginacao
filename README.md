# Simulador de Paginação - Sistemas Operacionais

## Sobre o Projeto

O Simulador de Paginação é uma aplicação web desenvolvida com Django que tem como objetivo demonstrar de forma visual e interativa o funcionamento da técnica de paginação utilizada pelos Sistemas Operacionais para gerenciamento de memória.

A aplicação permite configurar uma memória lógica, uma memória física e um tamanho de página, realizando automaticamente os cálculos necessários para representar a estrutura de páginas e quadros, além de possibilitar a tradução de endereços lógicos para endereços físicos.

O projeto foi desenvolvido com fins educacionais, auxiliando estudantes na compreensão dos conceitos fundamentais de gerenciamento de memória.

---

## Conceitos Abordados

### Memória Lógica

A memória lógica representa o espaço de endereçamento utilizado por um processo. É a memória que o programa "enxerga" durante sua execução.

### Memória Física

A memória física corresponde à memória RAM disponível no sistema, onde as páginas dos processos são armazenadas.

### Página

Uma página é um bloco de tamanho fixo em que a memória lógica é dividida.

### Quadro (Frame)

Um quadro é um bloco de tamanho fixo da memória física. Cada quadro possui o mesmo tamanho de uma página.

### Tabela de Páginas

A tabela de páginas é responsável por associar cada página lógica a um quadro físico da memória.

### Offset (Deslocamento)

O offset representa a posição de um dado dentro de uma página ou quadro.

### Tradução de Endereços

A tradução de endereços consiste na conversão de um endereço lógico para um endereço físico utilizando a tabela de páginas.

---

## Funcionalidades Implementadas

* Definição do tamanho da memória lógica.
* Definição do tamanho da memória física.
* Definição do tamanho da página.
* Cálculo automático da quantidade de páginas.
* Cálculo automático da quantidade de quadros.
* Exibição dos bits utilizados para representar cada página.
* Visualização da tabela de mapeamento Página → Quadro.
* Tradução de endereços lógicos para físicos.
* Visualização binária dos endereços.

---

## Tecnologias Utilizadas

### Back-end

* Python 3
* Django

### Front-end

* HTML5
* CSS3
* JavaScript

---

# Estrutura do Projeto

```text
paginacao/
│
├── forms.py
├── services.py
├── views.py
├── urls.py
│
├── templates/
│   └── paginacao/
│       ├── index.html
│       └── simulacao.html
│
└── static/
    └── paginacao/
        ├── css/
        │   └── style.css
        └── js/
            └── simulacao.js
```

---

# Como Executar o Projeto

## 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
```

Entrar na pasta do projeto:

```bash
cd simulador_paginacao
```

---

## 2. Criar ambiente virtual

### Windows

```bash
python -m venv venv
```

Ativar:

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
```

Ativar:

```bash
source venv/bin/activate
```

---

## 3. Instalar dependências

```bash
pip install django
```

ou

```bash
pip install -r requirements.txt
```

---

## 4. Aplicar migrações

```bash
python manage.py migrate
```

---

## 5. Executar o servidor

```bash
python manage.py runserver
```

---

## 6. Acessar no navegador

```text
http://127.0.0.1:8000/
```

---

# Exemplo de Simulação

### Entrada

```text
Memória Lógica: 16 KB

Memória Física: 128 KB

Tamanho da Página: 4 KB
```

### Resultado

```text
Quantidade de Páginas: 4

Quantidade de Quadros: 32

Bits para Página: 2

Bits para Offset: 12
```

### Tradução

Entrada:

```text
Página: 1

Offset: 89
```

Tabela:

```text
P1 → Q11
```

Resultado:

```text
Endereço Lógico

01 | 000001011001
```

↓

```text
Endereço Físico

01011 | 000001011001
```

---

# Objetivo Acadêmico

Este projeto foi desenvolvido para demonstrar na prática os conceitos estudados na disciplina de Sistemas Operacionais relacionados ao gerenciamento de memória por paginação.

A aplicação permite visualizar os cálculos e estruturas utilizadas internamente pelo sistema operacional, facilitando o entendimento do processo de tradução de endereços e do relacionamento entre memória lógica e memória física.

---

