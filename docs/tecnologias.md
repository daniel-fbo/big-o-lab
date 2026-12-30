# Análise das tecnologias

Revisão das escolhas do [guia do projeto](../North_Star.md). São recomendações: as decisões finais saem junto com os requisitos.

| Tecnologia | Avaliação | Principal cuidado |
| --- | --- | --- |
| FastAPI | Manter | Não medir dentro do processo da API |
| Docker | Manter | O isolamento não basta para um link público |
| NumPy | Manter | Entradas de escalas muito diferentes distorcem o ajuste |
| SQLite | Manter | Uma escrita por vez |
| Plotly | Manter, em versão reduzida | O pacote completo pesa alguns megabytes |
| pytest, Ruff, GitHub Actions | Manter | Separar os testes que precisam do Docker |
| mypy | Acrescentar | O plano fala em tipagem, mas não cita a ferramenta |

## FastAPI e segundo plano

`BackgroundTasks` roda no mesmo processo da API: se ela reiniciar, a análise se perde. Além disso, duas medições simultâneas disputam CPU e estragam os tempos.

**Recomendação:** um processo trabalhador separado, que executa uma análise por vez e usa a tabela de análises do SQLite como fila. Celery e Redis seriam peso extra sem ganho nesta escala.

## Docker

- **Medir dentro do container.** Iniciar um container custa muito mais que uma função rápida, então o tempo não pode ser medido por fora. Um container por análise, não por tamanho de entrada.
- **Limite de CPU afeta a medição.** `--cpus` funciona por cota: ao estourá-la, o processo é pausado e o tempo salta. Para medir, é melhor fixar um núcleo com `--cpuset-cpus`.
- **Limites mínimos:** `--network none`, `--memory`, `--pids-limit`, `--read-only`, `--cap-drop ALL`, `--security-opt no-new-privileges`, usuário sem privilégios e tempo máximo controlado por fora.
- **Acesso ao Docker equivale a root na máquina.** Só o trabalhador deve tê-lo, nunca a API.
- **A saída do container não é confiável.** O código enviado pode imprimir qualquer coisa: limitar o tamanho e validar o formato.
- **Antes de abrir ao público:** containers compartilham o kernel do host. Avaliar gVisor ou uma máquina virtual.

## Medição em Python

- `time.perf_counter_ns`, com coleta de lixo desligada durante a medição.
- Resumir as repetições pelo mínimo ou pela mediana: o ruído quase sempre soma tempo, e a média o absorve.
- Gerar a entrada fora do trecho medido e entregar uma cópia nova a cada repetição, pois a função pode alterá-la.
- Os tamanhos precisam ser adaptativos: `n = 1000` é pouco para O(n) e impossível para O(2ⁿ). Crescer até um orçamento de tempo.
- Fixar a versão do Python da imagem, para que os resultados sejam comparáveis.

## NumPy e o estimador

`numpy.linalg.lstsq` basta para ajustar `tempo = a·f(n) + b` em cada classe; o SciPy não é necessário.

- Comparar as classes pelo **erro relativo**. Com erro absoluto, só os maiores tamanhos contam.
- Descartar ajustes com `a` negativo.
- Tratar O(1) à parte: é só a constante, e as outras curvas sempre a imitam com `a` perto de zero.
- 2ⁿ estoura o `float64` a partir de `n = 1024`.
- A confiança pode vir da distância entre o melhor ajuste e o segundo. Se for pequena, mostrar os dois.

## SQLite

Suficiente para o projeto. Ativar o modo WAL, para a API ler enquanto o trabalhador escreve. Falta decidir entre `sqlite3` puro, que ensina mais SQL, e um ORM.

## Frontend

HTML e JavaScript sem framework atendem ao objetivo. O Plotly tem um pacote `basic`, bem menor, que cobre linhas e pontos. Exibir mensagens de erro com `textContent`, já que elas podem conter texto do código enviado.

## Decisões em aberto

1. `sqlite3` puro ou ORM?
2. Mínimo ou mediana para resumir as repetições?
3. Que tipos de entrada `resolver(entrada)` aceita: só lista de inteiros, ou também número e texto?
4. Qual o orçamento de tempo por análise?
5. Bibliotecas externas serão permitidas no código enviado?
