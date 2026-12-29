# Big O Lab

Você cola uma função Python, o sistema a executa com entradas cada vez maiores, mede o tempo e estima a complexidade: "isso está se comportando como O(n²)".

**Situação:** planejado, ainda sem código.

## Objetivo

Projeto em dupla para aprender backend e praticar requisitos, qualidade e testes. O frontend é secundário: existe para demonstrar o resultado.

## Como vai funcionar

1. O usuário envia uma função `resolver(entrada)`.
2. A API registra a análise e devolve um id.
3. Em segundo plano, o executor roda a função em um container isolado.
4. O medidor repete cada tamanho de entrada e resume os tempos.
5. O estimador compara os pontos com as curvas conhecidas e escolhe a que melhor os explica.
6. A página mostra o gráfico e o veredito.

## Partes do sistema

| Parte | Responsabilidade | Tecnologia |
| --- | --- | --- |
| API | Receber análises e devolver status e resultado | FastAPI |
| Executor | Rodar o código sem rede, com limite de CPU, memória e tempo | Docker |
| Medidor | Gerar entradas, repetir e resumir os tempos | Python |
| Estimador | Ajustar as curvas e indicar a confiança | NumPy |
| Persistência | Guardar as análises | SQLite |
| Frontend | Caixa de texto, botão e gráfico | HTML, JavaScript, Plotly |

## API (proposta inicial)

- `POST /analises`: recebe o código e devolve o id
- `GET /analises/{id}`: devolve o status e, quando pronto, o resultado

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

Classes previstas: O(1), O(log n), O(n), O(n log n), O(n²), O(n³) e O(2ⁿ).

## Limites conhecidos

- A estimativa é empírica: indica um comportamento, não prova a complexidade.
- O(n) e O(n log n) são quase iguais na prática. Em caso de dúvida, o sistema mostra as duas.
- O tipo de entrada muda o resultado: a mesma função pode ter melhor e pior caso diferentes.
- Com entradas pequenas, o custo fixo domina e a curva engana.
- Funções nativas do Python, como `sort()`, rodam em C e podem esconder o crescimento.

## Qualidade e testes

- **Unitários:** o estimador recebe pontos fixos de uma curva conhecida e deve acertar a classe.
- **Integração:** API com banco, e executor com Docker.
- **Casos hostis:** loop infinito, excesso de memória, acesso à rede e erro de sintaxe.
- **Ferramentas:** pytest, Ruff, tipagem e CI no GitHub Actions.

O estimador fica separado da medição porque o tempo varia a cada execução. Assim, ele pode ser testado com dados fixos.

## Divisão

- **Daniel:** API, persistência e estimador
- **Matheus:** executor e medidor
- **Os dois:** requisitos, CI, frontend e revisão dos PRs um do outro

Cada um lidera a sua frente, mas também pega issues na do outro.

Uma issue está pronta quando aponta para um requisito, cumpre os critérios de aceitação, tem testes passando e PR aprovado.

## Etapas

- [ ] Requisitos funcionais e não funcionais
- [ ] 10 issues para cada um
- [ ] Base: estrutura, testes, Ruff e CI
- [ ] Contrato JSON definitivo
- [ ] Medidor e estimador no terminal, só com código nosso
- [ ] Executor isolado e casos hostis
- [ ] API, segundo plano e banco
- [ ] Frontend
- [ ] Demonstração e README de portfólio

O sistema só vai para um link público depois de reforçar o isolamento.
