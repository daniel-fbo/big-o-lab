# North Star: Big O Lab

Guia técnico do projeto: escopo, arquitetura, fases e fluxo de trabalho.

**Sumário**

1. [Escopo](#1-escopo)
2. [Arquitetura](#2-arquitetura)
3. [Tecnologias](#3-tecnologias)
4. [Fases](#4-fases)
5. [Fluxo de trabalho](#5-fluxo-de-trabalho)

---

## 1. Escopo

O Big O Lab estima empiricamente a complexidade de uma função Python. O sistema executa a função com entradas crescentes, mede o tempo e indica a curva que melhor explica os pontos.

| Dentro | Fora |
|---|---|
| Funções Python no formato `resolver(entrada)` | Outras linguagens |
| Complexidade de tempo | Complexidade de espaço |
| Estimativa empírica com grau de confiança | Prova formal da complexidade |
| Execução isolada, com limites de recursos | Link público antes de reforçar o isolamento |
| API com processamento em segundo plano | Contas de usuário |
| Página de demonstração | Frontend com framework |

Classes previstas: O(1), O(log n), O(n), O(n log n), O(n²), O(n³) e O(2ⁿ).

### Limites conhecidos

- O(n) e O(n log n) são quase iguais na prática. Em caso de dúvida, o sistema mostra as duas.
- O tipo de entrada muda o resultado: a mesma função pode ter melhor e pior caso diferentes.
- Com entradas pequenas, o custo fixo domina e distorce a curva.
- Funções nativas do Python, como `sort()`, rodam em C e podem esconder o crescimento.

## 2. Arquitetura

- **API:** recebe as análises, valida o envio e devolve status e resultado.
- **Worker:** processa uma análise por vez, em um processo separado da API.
- **Executor:** roda o código enviado em um container sem rede, com limites de CPU, memória e tempo.
- **Medidor:** gera as entradas, repete as execuções e resume os tempos, dentro do container.
- **Estimador:** ajusta as curvas aos pontos e indica a classe e a confiança.
- **SQLite:** armazena as análises e serve de fila para o worker.
- **Frontend:** envia a função e mostra o gráfico e o veredito.

### Princípios

- O código enviado só é executado dentro do container.
- Só o worker tem acesso ao Docker, nunca a API.
- A saída do container não é confiável: o tamanho é limitado e o formato, validado.
- Duas medições nunca são executadas ao mesmo tempo.
- O estimador não depende da medição, para ser testado com pontos fixos.

### API

Proposta inicial, a ser fechada na issue #3:

- `POST /analises`: recebe o código e devolve o id.
- `GET /analises/{id}`: devolve o status e, quando pronto, o resultado.

```json
{
  "status": "ok",
  "pontos": [
    { "n": 100, "tempo_ms": 0.12 },
    { "n": 200, "tempo_ms": 0.47 }
  ],
  "estimativa": { "classe": "O(n^2)", "confianca": "alta" }
}
```

## 3. Tecnologias

| Tecnologia | Papel |
|---|---|
| Python 3.12 ou mais recente | Linguagem |
| FastAPI | API |
| Docker | Execução isolada do código enviado |
| NumPy | Ajuste das curvas |
| SQLite | Dados e fila de análises |
| HTML, JavaScript e Plotly | Página de demonstração |
| pytest | Testes unitários e de integração |
| Ruff e mypy | Estilo e tipagem |
| GitHub Actions | Integração contínua |

Os cuidados com cada tecnologia e as decisões em aberto estão em [docs/tecnologias.md](docs/tecnologias.md).

## 4. Fases

As fases 1 e 2 formam a primeira versão utilizável: análise de funções próprias pelo terminal, sem API nem Docker.

### Fase 1: Base

| Issue | Responsável | Depende de |
|---|---|---|
| [#1 Definir os requisitos funcionais e não funcionais](https://github.com/daniel-fbo/big-o-lab/issues/1) | Daniel | — |
| [#2 Completar a base de testes, tipagem e CI](https://github.com/daniel-fbo/big-o-lab/issues/2) | Matheus | — |
| [#3 Definir o contrato JSON da API](https://github.com/daniel-fbo/big-o-lab/issues/3) | Daniel | #1 |

### Fase 2: Medidor e estimador

| Issue | Responsável | Depende de |
|---|---|---|
| [#4 Medidor: gerar as entradas de teste](https://github.com/daniel-fbo/big-o-lab/issues/4) | Matheus | #1, #2 |
| [#5 Medidor: medir e resumir os tempos](https://github.com/daniel-fbo/big-o-lab/issues/5) | Matheus | #4 |
| [#6 Medidor: escolher os tamanhos de entrada](https://github.com/daniel-fbo/big-o-lab/issues/6) | Matheus | #5 |
| [#7 Estimador: ajustar as curvas conhecidas](https://github.com/daniel-fbo/big-o-lab/issues/7) | Daniel | #2 |
| [#8 Estimador: escolher a classe e indicar a confiança](https://github.com/daniel-fbo/big-o-lab/issues/8) | Daniel | #7 |
| [#9 Ligar medidor e estimador no terminal](https://github.com/daniel-fbo/big-o-lab/issues/9) | Daniel | #6, #8 |

### Fase 3: Executor isolado

| Issue | Responsável | Depende de |
|---|---|---|
| [#10 Executor: criar a imagem Docker](https://github.com/daniel-fbo/big-o-lab/issues/10) | Matheus | #6 |
| [#11 Executor: rodar o código e coletar o resultado](https://github.com/daniel-fbo/big-o-lab/issues/11) | Matheus | #3, #10 |
| [#12 Executor: aplicar os limites de recursos](https://github.com/daniel-fbo/big-o-lab/issues/12) | Matheus | #11 |
| [#13 Executor: testar os casos hostis](https://github.com/daniel-fbo/big-o-lab/issues/13) | Matheus | #12 |

### Fase 4: API e segundo plano

| Issue | Responsável | Depende de |
|---|---|---|
| [#14 Persistência: modelar e criar o banco](https://github.com/daniel-fbo/big-o-lab/issues/14) | Daniel | #3 |
| [#15 API: criar e consultar análises](https://github.com/daniel-fbo/big-o-lab/issues/15) | Daniel | #3, #14 |
| [#16 API: validar entradas e padronizar erros](https://github.com/daniel-fbo/big-o-lab/issues/16) | Daniel | #15 |
| [#17 Processar as análises em segundo plano](https://github.com/daniel-fbo/big-o-lab/issues/17) | Daniel | #8, #12, #14 |

### Fase 5: Frontend e entrega

| Issue | Responsável | Depende de |
|---|---|---|
| [#18 Frontend: enviar a função e acompanhar o status](https://github.com/daniel-fbo/big-o-lab/issues/18) | Matheus | #15, #16 |
| [#19 Frontend: mostrar o gráfico e o veredito](https://github.com/daniel-fbo/big-o-lab/issues/19) | Daniel | #17, #18 |
| [#20 Testar de ponta a ponta e preparar a demonstração](https://github.com/daniel-fbo/big-o-lab/issues/20) | Matheus | #13, #17, #19 |

### Redução de escopo

Se necessário, o frontend (#18 e #19) é adiado. A demonstração passa a usar as requisições de `http/`.

### Critérios comuns a todas as issues

- [ ] O projeto instala do zero e os testes passam.
- [ ] As regras novas têm testes.
- [ ] As requisições novas estão em `http/`.
- [ ] As decisões relevantes estão em `docs/decisoes/`.

## 5. Fluxo de trabalho

### Git

Há duas branches permanentes:

- **`main`:** só recebe fases concluídas, sempre por Pull Request vindo da `dev`.
- **`dev`:** reúne as issues da fase em andamento.

1. Atualize a `dev` e crie a branch a partir dela, como `feat/ajuste-de-curvas`.
2. Faça commits pequenos, cada um com uma mudança que faça sentido sozinha.
3. Abra um PR para a `dev`, com referência à issue. O outro integrante revisa.
4. Após o merge, apague a branch e marque as tarefas concluídas na issue.
5. Ao concluir a fase, abra um PR da `dev` para a `main` com `Closes #N` para cada issue. Use **merge commit**, não squash, para as duas branches não divergirem.

### Política de commits

Formato: `tipo: descrição`, tudo em letras minúsculas.

| Tipo | Quando usar | Exemplo |
|---|---|---|
| `feat` | Funcionalidade nova | `feat: ajusta curvas por mínimos quadrados` |
| `fix` | Correção de erro | `fix: descarta ajuste com coeficiente negativo` |
| `test` | Criação ou ajuste de testes | `test: cobre loop infinito no executor` |
| `doc` | Documentação | `doc: explica como rodar o projeto` |
| `infra` | Docker, CI e deploy | `infra: cria a imagem do executor` |
| `chore` | Manutenção, dependências e refatoração | `chore: atualiza o .gitignore` |

### Registro de decisões

Quando houver mais de um caminho razoável, crie um arquivo curto em `docs/decisoes/` com o **contexto**, as **opções**, a **escolha** e as **consequências**.
