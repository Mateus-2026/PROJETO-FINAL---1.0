# Terra em Foco

Site educativo desenvolvido em Flask sobre clima, aquecimento global, desmatamento e notícias ambientais.

O projeto apresenta os temas em páginas separadas, utiliza templates HTML com navegação responsiva e consulta um feed RSS público na página de notícias.

## Funcionalidades

- Página inicial com visão geral dos temas ambientais.
- Página sobre clima e seus principais aspectos.
- Página sobre aquecimento global e seus impactos.
- Página sobre desmatamento e a importância das florestas.
- Página de notícias que exibe até quatro matérias recentes.
- Tratamento de falhas de conexão e conteúdos indisponíveis.
- Navegação feita com elementos HTML nativos.

## Tecnologias

- Python
- Flask
- HTML
- CSS
- XML e RSS

## Estrutura do projeto

```text
M7L01/
├── app.py
├── requirements.txt
├── static/
│   ├── style.css
│   └── img/
└── templates/
    ├── base.html
    ├── index.html
    ├── clima.html
    ├── impactos.html
    ├── florestas.html
    └── noticias.html
```

## Como executar

### Pré-requisitos

- Python 3.10 ou superior
- `pip`

### Instalação

1. Clone ou baixe este repositório.

```bash
git clone <URL_DO_REPOSITORIO>
cd M7L01
```

2. Crie um ambiente virtual.

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Inicie o servidor:

```bash
python app.py
```

5. Acesse no navegador:

```text
http://127.0.0.1:5000
```

## Rotas disponíveis

 Início > `/` 
 Clima > `/clima` 
 Aquecimento global > `/aquecimento-global` 
 Desmatamento > `/desmatamento` 
 Notícias > `/noticias` 

## Notícias

A página de notícias busca informações no feed RSS de clima e meio ambiente do The Guardian.

- Não é necessária nenhuma chave de API.
- É necessária uma conexão ativa com a internet.
- O feed possui um limite de tempo de seis segundos, para evitar erros.
- Caso o feed esteja indisponível, uma mensagem informa o usuário e o restante do site continua funcionando.

