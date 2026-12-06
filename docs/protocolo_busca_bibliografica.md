# Protocolo de busca bibliográfica

## 1. Tema e objetivo

**Tema:** Uma análise empírica da consistência de modelos de linguagem de grande escala na avaliação da manutenibilidade de código.

**Objetivo do levantamento:** identificar estudos sobre consistência, repetibilidade e não determinismo de LLMs, sua utilização na avaliação da qualidade de código e métodos de avaliação da manutenibilidade, de modo a fundamentar o experimento e identificar possíveis lacunas de pesquisa.

**Tipo de levantamento:** revisão direcionada da literatura, sem pretensão de exaustividade.

## 2. Bases científicas

- [IEEE Xplore](https://ieeexplore.ieee.org/Xplore/home.jsp)
- [ACM Digital Library](https://dl.acm.org/)
- [SpringerLink](https://link.springer.com/)
- [ScienceDirect](https://www.sciencedirect.com/)
- [SOL — SBC OpenLib](https://sol.sbc.org.br/index.php/indice)

## 3. Strings de busca

### S01 — Consistência de LLMs em Engenharia de Software

```text
("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT")
AND
("consistency" OR "non-determinism" OR "nondeterminism" OR "repeatability" OR "reproducibility" OR "determinism" OR "variability")
AND
("software engineering" OR "code review" OR "code quality" OR "source code")
```

**Finalidade:** identificar estudos sobre estabilidade e repetibilidade das respostas de LLMs em atividades de Engenharia de Software.

### S02 — Avaliação da qualidade de código por LLMs

```text
("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT")
AND
("code quality" OR "software quality" OR "maintainability" OR "modularity" OR "analysability" OR "analyzability" OR "modifiability")
AND
("assessment" OR "evaluation" OR "measurement" OR "judgment" OR "rating")
```

**Finalidade:** identificar trabalhos que utilizam LLMs para avaliar a qualidade e a manutenibilidade do código-fonte.

### S03 — LLMs como avaliadores

```text
("LLM-as-a-judge" OR "LLM as a judge" OR "LLM-based evaluation" OR "LLM evaluator" OR "large language model evaluator")
AND
("consistency" OR "reliability" OR "agreement" OR "repeatability" OR "reproducibility" OR "robustness")
```

**Finalidade:** identificar métodos e métricas para avaliar a confiabilidade e a concordância das classificações produzidas por LLMs.

### S04 — Modelos e métricas de manutenibilidade

```text
("software maintainability" OR "code maintainability" OR "ISO/IEC 25010" OR "ISO 25010")
AND
("quality assessment" OR "quality model" OR "quality metrics" OR "evaluation" OR "measurement")
```

**Finalidade:** fundamentar a construção da rubrica de avaliação de modularidade, analisabilidade e modificabilidade.

### S05 — Busca em português

```text
("modelos de linguagem" OR "LLM" OR "LLMs" OR "ChatGPT" OR "inteligência artificial generativa")
AND
("qualidade de código" OR "qualidade de software" OR "revisão de código" OR "manutenibilidade" OR "consistência" OR "reprodutibilidade" OR "não determinismo")
```

**Finalidade:** identificar estudos nacionais, especialmente nos anais disponíveis na SBC OpenLib.

## 4. Critérios de inclusão

| ID | Critério |
| --- | --- |
| CI01 | Artigos científicos publicados oficialmente em anais de conferências, simpósios, congressos ou workshops científicos. |
| CI02 | Publicações indexadas ou disponibilizadas em pelo menos uma das cinco bases selecionadas. |
| CI03 | Estudos com relação direta ou complementar ao objetivo da pesquisa, identificados pelas strings de busca ou por busca complementar documentada. |
| CI04 | Artigos escritos em português ou inglês. |
| CI05 | Trabalhos que apresentem contribuição científica, metodológica ou experimental relevante para a pesquisa. |
| CI06 | Estudos envolvendo LLMs publicados entre janeiro de 2022 e a data de realização da busca, em dezembro de 2026. |
| CI07 | Trabalhos anteriores a 2022 poderão ser incluídos quando fundamentarem modelos, métodos ou métricas de qualidade de software. |

## 5. Critérios de exclusão

| ID | Critério |
| --- | --- |
| CE01 | Preprints sem publicação oficial confirmada em evento científico. |
| CE02 | Blogs, notícias, documentação técnica e materiais comerciais. |
| CE03 | Registros duplicados, mantendo-se uma única versão oficial de cada artigo. |
| CE04 | Estudos sem relação direta ou complementar com o objeto da pesquisa. |
| CE05 | Resumos de apresentações, tutoriais e pôsteres sem contribuição científica substancial. |
| CE06 | Trabalhos cuja publicação em evento científico oficial não possa ser confirmada. |
| CE07 | Artigos de periódicos, livros e capítulos de livros que não constituam artigos publicados em anais de eventos científicos. |

**Observação:** artigos de conferências publicados como capítulos de volumes de anais podem ser incluídos se a natureza da publicação e o vínculo com o evento forem confirmados. Livros completos não integram o corpus. Normas técnicas, como a ISO/IEC 25010, poderão ser utilizadas como fundamentação normativa, mas não serão contabilizadas como artigos selecionados.

## 6. Procedimento de seleção

1. Executar as strings nas bases selecionadas, adaptando apenas a sintaxe às limitações de cada portal e registrando as adaptações.
2. Registrar a base, a string, a data da busca e a quantidade de resultados, quando disponível.
3. Remover duplicatas por DOI ou título.
4. Realizar a triagem dos títulos e resumos aplicando os critérios de inclusão e exclusão.
5. Confirmar o veículo de publicação e recuperar os textos integrais.
6. Para artigos com acesso restrito, tentar a recuperação pelo Portal de Periódicos CAPES, mediante autenticação CAFe pela UFC. A restrição de acesso não constitui, por si só, critério de exclusão.
7. Ler os textos integrais e registrar a decisão final de inclusão ou exclusão, com justificativa.

## 7. Situação do levantamento

- A01 a A09: verificados pelo pesquisador; a seleção definitiva depende da aplicação dos critérios e da leitura integral.
- A10: identificado pelo pesquisador como livro; não incluir automaticamente no corpus. Caso se trate de um artigo individual em anais publicados como volume de livro, reavaliar conforme CI01 e CE07.
- A11 a A13: sem confirmação adicional nesta etapa.

O levantamento inicial foi realizado por buscas direcionadas aos domínios das bases. Não há registro de execução integral de todas as strings nos mecanismos internos autenticados; portanto, não devem ser apresentados totais de identificação ou exclusão como resultados de uma revisão sistemática completa.
