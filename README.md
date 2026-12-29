# Big O Lab

Você cola uma função Python, o sistema a executa com entradas cada vez maiores, mede o tempo e estima a complexidade: "isso está se comportando como O(n²)".

> **Situação:** estrutura pronta, funcionalidades ainda não implementadas.

## Como vai funcionar

1. O usuário envia uma função `resolver(entrada)`.
2. A API registra a análise e devolve um id.
3. Em segundo plano, o executor roda a função em um container isolado.
4. O medidor repete cada tamanho de entrada e resume os tempos.
5. O estimador compara os pontos com as curvas conhecidas.
6. A página mostra o gráfico e o veredito.

A estimativa é empírica: indica um comportamento, não prova a complexidade.

## Estrutura

```
src/bigolab/
├── api/            # recebe análises, devolve status e resultado
├── executor/       # roda o código em container isolado
├── medidor/        # gera entradas, repete e resume os tempos
├── estimador/      # ajusta as curvas e indica a confiança
└── persistencia/   # guarda as análises
frontend/           # página com formulário e gráfico
testes/
├── unitarios/      # rápidos, sem Docker
└── integracao/     # API com banco, executor com Docker
docs/               # decisões e análises
```

## Stack

`Python` · `FastAPI` · `NumPy` · `SQLite` · `Docker` · `Plotly` · `pytest` · `Ruff` · `mypy` · `GitHub Actions`

## Desenvolvimento

Requer Python 3.12 ou mais recente e pip 25.1 ou mais recente.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e . --group dev
```

Antes de abrir um PR:

```bash
ruff check .
ruff format --check .
mypy
pytest
```

## Documentação

- [Plano do projeto](BIGO.md): API proposta, limites conhecidos e etapas
- [Análise das tecnologias](docs/tecnologias.md)
- [Issues](https://github.com/daniel-fbo/big-o-lab/issues)

## Autores

Feito em dupla por [Daniel Filipe](https://github.com/daniel-fbo) (API, persistência e estimador) e [Matheus Moretti Soares](https://github.com/Boynic3) (executor e medidor).
