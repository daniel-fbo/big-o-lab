# Big O Lab

Estimador **empírico de complexidade** para funções Python. O sistema executa a função com entradas crescentes em um container isolado, mede o tempo e indica a classe que melhor explica os pontos, como O(n log n) ou O(n²).

> **Situação:** estrutura pronta, funcionalidades ainda não implementadas.

## Funcionalidades previstas

- Análise de funções no formato `resolver(entrada)`
- Execução isolada, sem rede e com limites de CPU, memória e tempo
- Tamanhos de entrada adaptados à velocidade da função
- Classes de O(1) a O(2ⁿ), com grau de confiança
- API com processamento em segundo plano
- Página com gráfico dos pontos e da curva ajustada

A estimativa indica um comportamento, não prova a complexidade.

## Arquitetura

```
Frontend ── HTTP ── API ── SQLite (análises e fila)
                              │
                            worker ── container (medidor + código enviado)
                              │
                          estimador
```

1. O cliente envia uma função `resolver(entrada)`.
2. A API registra a análise e devolve um id.
3. O worker roda a função em um container isolado, onde o medidor repete cada tamanho de entrada e resume os tempos.
4. O estimador compara os pontos com as curvas conhecidas.
5. O cliente consulta a análise e recebe os pontos e a classe estimada.

A API e o worker compartilham o mesmo código e são executados como processos separados.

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
docs/decisoes/      # registro de decisões
http/               # requisições de exemplo
```

## Stack

- **Servidor:** `Python` · `FastAPI` · `NumPy` · `SQLite` · `Docker`
- **Web:** `HTML` · `JavaScript` · `Plotly`
- **Qualidade e infraestrutura:** `pytest` · `Ruff` · `mypy` · `GitHub Actions`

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

- [Guia do projeto](North_Star.md): escopo, fases, fluxo no Git e política de commits
- [Análise das tecnologias](docs/tecnologias.md): cuidados e decisões em aberto
- [Issues](https://github.com/daniel-fbo/big-o-lab/issues)

## Autores

[Daniel Filipe](https://github.com/daniel-fbo) e [Matheus Moretti Soares](https://github.com/Boynic3).
