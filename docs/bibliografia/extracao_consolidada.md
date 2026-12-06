# Extração consolidada revisada

Fichamentos históricos detalhados: `historico_pre_auditoria/extracao_consolidada.md`. A03 e R35 não são citadas na versão revisada; foram mantidas exclusivamente como histórico. A seguir, matriz de evidências e limitações atualizada.

## R01 — A survey on large language models for software engineering

- Fonte: https://doi.org/10.1007/s11432-025-4670-0
- Evidência: 1, 41
- Método: Survey de modelos e aplicações em engenharia de software; 926 estudos, 112 tarefas.
- Resultado utilizável: O panorama cobre aplicações em cinco fases do desenvolvimento e discute segurança, confiabilidade e avaliação.
- Limitação: Não mede a consistência das notas de manutenibilidade.
- Seções: 01_introducao; 02_fundamentacao_teorica

## R02 — Using LLMs to enhance code quality: A systematic literature review

- Fonte: https://doi.org/10.1016/j.infsof.2025.107960
- Evidência: 1, 20
- Método: Revisão sistemática de 49 estudos até setembro de 2024.
- Resultado utilizável: Refatoração e detecção de smells predominam; confiabilidade de refatorações geradas permanece limitada.
- Limitação: Geração e melhoria de código não equivalem a julgamento repetido; cobertura temporal limitada.
- Seções: 01_introducao

## R03 — Code generation with large language models: a survey from neural program synthesis to autonomous software development

- Fonte: https://doi.org/10.1007/s10489-026-07230-0
- Evidência: 1
- Método: Survey histórico e técnico de síntese de programas, arquiteturas e avaliações.
- Resultado utilizável: Desempenho depende de linguagem, tarefa e modelo; permanecem desafios de corretude e segurança.
- Limitação: Não usar métricas de geração como medidas de avaliação ordinal.
- Seções: 02_fundamentacao_teorica

## R04 — Landscape and Taxonomy of Prompt Engineering Patterns in Software Engineering

- Fonte: https://doi.org/10.1109/MITP.2024.3525458
- Evidência: 1, 8
- Método: Taxonomia de padrões de engenharia de prompt baseada em revisão sistemática conduzida no início de 2023.
- Resultado utilizável: Distingue design do prompt, ajustes de parâmetros e adaptação do modelo; destaca importância de instruções estruturadas.
- Limitação: Taxonomia não valida a rubrica utilizada neste experimento.
- Seções: 02_fundamentacao_teorica

## R05 — Empirical insights on the use of large language models in software verification and validation: evidence from the Brazilian IT industry

- Fonte: https://doi.org/10.1007/s10664-026-10971-8
- Evidência: 1, 25, 27
- Método: Survey exploratório com 39 profissionais de software brasileiros.
- Resultado utilizável: Participantes relatam benefícios em automação e testes, além de dificuldades de confiabilidade, explicabilidade e integração.
- Limitação: Amostra por conveniência e autorrelato, sem generalização estatística. Edição 2027, copyright e aceite em 2026.
- Seções: 01_introducao

## R06 — Quality assurance of LLM-generated code: Addressing non-functional quality characteristics

- Fonte: https://doi.org/10.1016/j.jss.2026.112885
- Evidência: 1, 19–20
- Método: Revisão de 109 trabalhos, dois workshops com profissionais e análise de patches com três LLMs, orientada pela ISO/IEC 25010.
- Resultado utilizável: Profissionais priorizam manutenibilidade; otimização de características não funcionais por prompts mostrou instabilidade.
- Limitação: O objeto é código gerado e otimização; não replica o nosso desenho.
- Seções: 01_introducao; 03_trabalhos_relacionados

## R07 — Evaluating the Effectiveness of LLMs in Fixing Maintainability Issues in Real-World Projects

- Fonte: https://doi.org/10.1109/SANER64311.2025.00069
- Evidência: 1, 10
- Método: 127 problemas de manutenibilidade em dez repositórios; Copilot Chat, Llama 3.1; avaliação humana complementar.
- Resultado utilizável: Llama few-shot corrigiu 44,9% dos métodos, mas soluções frequentemente introduziram erros ou problemas de manutenibilidade.
- Limitação: Corrigir problemas sinalizados pelo SonarQube é distinto de atribuir notas; não comparar percentuais diretamente.
- Seções: 03_trabalhos_relacionados; 06_discussao

## R08 — An overview of evaluation and enhancement methods for code generation by large language models

- Fonte: https://doi.org/10.1016/j.infsof.2026.108185
- Evidência: 1
- Método: Revisão de avaliação e melhoria de código gerado em quatro dimensões adaptadas da ISO/IEC 25010.
- Resultado utilizável: Manutenibilidade e eficiência são menos estudadas que corretude funcional e segurança no corpus analisado.
- Limitação: Não permite afirmar que inexiste trabalho anterior de avaliação repetida.
- Seções: 01_introducao

## R09 — Systematic literature review on software code smell detection approaches

- Fonte: https://doi.org/10.1016/j.jss.2026.112784
- Evidência: 1, 24–25
- Método: Revisão de 86 estudos publicados de 2014 a 2024 sobre detecção de smells por ferramentas, ML e DL.
- Resultado utilizável: Diferentes técnicas usam métricas e representações do código; desbalanceamento e cobertura de tipos de smells permanecem desafios.
- Limitação: Detecção de smells não mede diretamente as três subcaracterísticas da rubrica.
- Seções: 02_fundamentacao_teorica

## R10 — Usage patterns of software product metrics in assessing developers’ output: A comprehensive study

- Fonte: https://doi.org/10.1016/j.infsof.2025.107935
- Evidência: 1, 18–19
- Método: Estudos empíricos sobre uso de métricas de produto e estudo industrial de avaliação de produção de desenvolvedores.
- Resultado utilizável: LOC pode ser manipulado; métricas de análise estática não refletem necessariamente contribuição individual à qualidade.
- Limitação: Não testa associação de LOC com consistência de LLMs; sustenta apenas cautela com proxies.
- Seções: 02_fundamentacao_teorica

## R11 — Guidelines for empirical studies in software engineering involving large language models

- Fonte: https://doi.org/10.1007/s10664-026-10922-3
- Evidência: 1, 53–55
- Método: Taxonomia de sete tipos de estudos e oito diretrizes de condução e relato, elaboradas colaborativamente.
- Resultado utilizável: Recomenda reportar modelos, parâmetros, prompts, repetições, registros, baselines, validação humana e limitações.
- Limitação: Não alegar cumprimento integral: não há baseline aberto nem padrão-ouro humano; edição 2027, aceite em 2026.
- Seções: 03_trabalhos_relacionados; 07_ameacas_validade

## R12 — Empirical benchmarking of large language models for data science coding: a multidimensional evaluation

- Fonte: https://doi.org/10.1007/s10664-026-10927-y
- Evidência: 1, 34
- Método: Sete LLMs, 814 problemas Python de ciência de dados; protocolo separa replicações independentes e tentativas com feedback.
- Resultado utilizável: Consistência varia para prompts idênticos, e o ranking dos modelos depende da dimensão de avaliação.
- Limitação: Problemas de geração de código, não avaliações de manutenibilidade.
- Seções: 03_trabalhos_relacionados; 06_discussao

## R13 — An Empirical Study of the Non-Determinism of ChatGPT in Code Generation

- Fonte: https://doi.org/10.1145/3697010
- Evidência: 1
- Método: 829 problemas de três benchmarks; mede similaridade sintática, estrutural e semântica.
- Resultado utilizável: Temperatura zero reduziu, mas não eliminou, não determinismo na geração de código.
- Limitação: Não se pode transferir as magnitudes de variação para notas ordinais.
- Seções: 01_introducao; 03_trabalhos_relacionados; 06_discussao

## R14 — Mutation-based Consistency Testing for Evaluating the Code Understanding Capability of LLMs

- Fonte: https://doi.org/10.1145/3644815.3644946
- Evidência: 1, 5–9
- Método: Mutações em pares código-descrição no HumanEval-X; GPT-3.5 e GPT-4.
- Resultado utilizável: Capacidade de detectar incompatibilidades varia com tipo de mutação e linguagem.
- Limitação: Consistência semântica entre artefatos, não igualdade de avaliações repetidas.
- Seções: 03_trabalhos_relacionados

## R15 — Assessing Coherency and Consistency of Code Execution Reasoning by Large Language Models

- Fonte: https://doi.org/10.1145/3744916.3773272
- Evidência: 1
- Método: CES, 16 LLMs, HumanEval, coerência de simulação e consistência entre casos de teste.
- Resultado utilizável: Raciocínio coerente não garante valores corretos; consistência entre testes predominantemente fraca ou aleatória.
- Limitação: Construto de consistência distinto, não comparar valores numéricos diretamente.
- Seções: 02_fundamentacao_teorica; 03_trabalhos_relacionados

## R16 — Skyt: Prompt Contracts for Software Repeatability in LLM-Assisted Development

- Fonte: https://doi.org/10.1145/3793302.3793318
- Evidência: 1–5, 6
- Método: Contratos de prompt, ambiente fixado e reparo limitado; 15 tarefas, 3 modelos, 5 temperaturas e 20 execuções por configuração (4.500 amostras).
- Resultado utilizável: Contratos e reparos melhoram repetibilidade ancorada, sem tornar o modelo determinístico.
- Limitação: Nosso parser remove apenas Markdown, não repara notas nem gera âncoras.
- Seções: 03_trabalhos_relacionados

## R17 — Large language models as judges: recent advances in LLM-based evaluation, critique, preference modeling, and feedback for text and code

- Fonte: https://doi.org/10.1007/s10462-026-11652-0
- Evidência: 1, 17, 39
- Método: Survey de julgamento por LLM, taxonomia, estratégias de prompt e vieses.
- Resultado utilizável: Avaliação escalável é promissora, mas demanda calibração, protocolos padronizados e validação.
- Limitação: Vieses relatados na literatura não comprovam viés dos dois modelos deste estudo.
- Seções: 02_fundamentacao_teorica

## R18 — Can Large Language Models Serve as Evaluators for Code Summarization?

- Fonte: https://doi.org/10.1109/TSE.2025.3595283
- Evidência: 1, 11
- Método: CODERPE, avaliadores com papéis diversos e quatro dimensões para sumários de código.
- Resultado utilizável: Correlação de Spearman com avaliações humanas de 80,18%, conforme o resumo do artigo.
- Limitação: Avalia sumários, e não código em si; nosso estudo não possui notas humanas.
- Seções: 03_trabalhos_relacionados; 06_discussao

## R19 — Are LLMs reliable code reviewers? systematic overcorrection in requirement conformance judgement

- Fonte: https://doi.org/10.1007/s10515-026-00638-5
- Evidência: 1, 25, 27
- Método: Cinco LLMs, três benchmarks e variação de prompts de julgamento; filtro baseado em testes.
- Resultado utilizável: Modelos rejeitam implementações corretas; explicações e reparos podem agravar falsos negativos.
- Limitação: Estreita relação temática e de autoria com A02; citar em conjunto, sem tratá-los como replicações independentes.
- Seções: 03_trabalhos_relacionados; 06_discussao

## R20 — CodeQUEST: Evaluation and improvement of code quality using LLMs

- Fonte: https://doi.org/10.1109/ISSREW67781.2025.00060
- Evidência: 1, 7
- Método: Framework avaliador/otimizador em exemplos Python e JavaScript, comparando notas com proxies Pylint, Radon e Bandit.
- Resultado utilizável: Os escores apresentaram associações com ferramentas de referência, e o otimizador melhorou qualidade segundo as métricas empregadas.
- Limitação: Correlação com proxies não estabelece acurácia das notas; o estudo não é nosso experimento de repetição.
- Seções: 03_trabalhos_relacionados; 06_discussao

## R21 — CodeSift: An LLM-Based Reference-Less Framework for Automatic Code Validation

- Fonte: https://doi.org/10.1109/CLOUD62652.2024.00052
- Evidência: 1, 6
- Método: Framework de validação funcional sem executar código ou exigir solução de referência; três datasets e duas linguagens.
- Resultado utilizável: Abordagem superou baselines comparadas e mostrou alinhamento com preferências de especialistas em teste interno.
- Limitação: Validação funcional e ensemble não correspondem a avaliação ordinal de manutenibilidade.
- Seções: 02_fundamentacao_teorica

## R22 — PROBE: Benchmarking code generation in large language models

- Fonte: https://doi.org/10.1007/s10664-026-10904-5
- Evidência: 1, 36, 38
- Método: Benchmark de 1.651 problemas, cinco linguagens e seis LLMs; corretude, proximidade de solução e qualidade.
- Resultado utilizável: Desempenho depende da linguagem e do tamanho do modelo; feedback melhorou desempenho nas condições estudadas.
- Limitação: Geração não equivale a julgamento; edição 2027, aceite em 2026.
- Seções: 02_fundamentacao_teorica

## R23 — An Evaluation Framework for Software Unit Tests Generated by Large Language Models

- Fonte: https://doi.org/10.1109/ISSREW67781.2025.00081
- Evidência: 1, 8
- Método: Avalia testes gerados por GPT-4o e Llama 3 em dez programas Java, com validade, efetividade e legibilidade.
- Resultado utilizável: Dimensões de avaliação apresentam resultados distintos conforme modelo e prompt.
- Limitação: Objeto são testes unitários gerados; métricas não foram aplicadas ao nosso dataset.
- Seções: 02_fundamentacao_teorica

## R24 — AI-assisted code refactoring: Where can it be helpful and where do humans outperform it?

- Fonte: https://doi.org/10.1016/j.jss.2026.112862
- Evidência: 1, 12–13
- Método: Experimento cruzado com desenvolvedores juniores, refatoração orientada a padrões e princípios SOLID.
- Resultado utilizável: Soluções assistidas se destacaram na implementação; humanos foram melhores em etapas de identificação e interpretação do problema.
- Limitação: Não é comparação de modelos como avaliadores; não inferir desempenho humano no nosso corpus.
- Seções: 06_discussao

## R25 — LLM Agents as Feedback Tools for Software Architecture

- Fonte: https://doi.org/10.1109/IS71416.2026.11727436
- Evidência: 1, 8
- Método: SmellBench; 11 configurações de agentes em 65 smells arquiteturais validados por especialistas no scikit-learn.
- Resultado utilizável: Melhor agente reparou 47,7% dos problemas; não se encontrou evidência de que efetividade do reparo prediga qualidade da explicação.
- Limitação: Nível arquitetural diferente de classe isolada; não transferir conclusões diretamente.
- Seções: 06_discussao

## R26 — Understanding code semantics: a benchmark study of LLMs

- Fonte: https://doi.org/10.1007/s10009-026-00842-4
- Evidência: 1
- Método: Sete LLMs, onze funções Python com variantes semanticamente equivalentes e não equivalentes.
- Resultado utilizável: Erros na classificação de equivalência: 41% sem contexto e 29% com contexto, nos casos equivalentes.
- Limitação: Robustez a transformação de código, não estabilidade em entradas idênticas.
- Seções: 02_fundamentacao_teorica

## A01 — Revisiting the Non-Determinism of Code Generation by the GPT-3.5 Large Language Model

- Fonte: https://doi.org/10.1109/SANER64311.2025.00012
- Evidência: 1, 4–9
- Método: Tree of Thoughts em GPT-3.5 Turbo; 829 problemas, três benchmarks.
- Resultado utilizável: Tree of Thoughts reduziu a inconsistência; efeito menor na divergência semântica em HumanEval.
- Limitação: Um modelo e custo limitaram comparação de temperaturas; não adotar ToT retroativamente.
- Seções: 03_trabalhos_relacionados; 06_discussao

## A02 — Uncovering Systematic Failures of LLMs in Verifying Code Against Natural Language Specifications

- Fonte: https://doi.org/10.1109/ASE63991.2025.00323
- Evidência: 1–4
- Método: Avaliação de conformidade de código a requisitos, com variações de prompt.
- Resultado utilizável: Modelos rejeitam código correto e instruções mais elaboradas podem agravar erros de julgamento.
- Limitação: Ver R19; resultados sobre corretude não medem repetibilidade das notas.
- Seções: 03_trabalhos_relacionados; 06_discussao

## A04 — Evaluating Source Code Quality with Large Language Models: a comparative study

- Fonte: https://doi.org/10.1145/3701625.3701650
- Evidência: 3–5, 10
- Método: 1.641 classes Java de dois projetos; GPT-3.5 Turbo e comparação adicional com GPT-4o e SonarQube.
- Resultado utilizável: Notas LLM e ratings SonarQube não são equivalentes; autores apontam necessidade de investigar variabilidade.
- Limitação: Trabalho mais próximo; nosso estudo não usa SonarQube como referência e mede repetição direta por atributo.
- Seções: 01_introducao; 03_trabalhos_relacionados; 06_discussao

## A05 — Reflections on the Reproducibility of Commercial LLM Performance in Empirical Software Engineering Studies

- Fonte: https://doi.org/10.1145/3744916.3773207
- Evidência: 1, 4–5, 10–11
- Método: Revisão de 85 artigos ICSE/ASE 2024; cinco estudos efetivamente executáveis para reprodução.
- Resultado utilizável: Nenhuma reprodução integral; duas parciais, três divergentes; artefatos incompletos e mudanças de modelos dificultam reprodução.
- Limitação: Cinco estudos executáveis; não estabelece quantidade universal de repetições. Nome do último autor conforme bloco ACM do PDF; conferir exportação da editora.
- Seções: 01_introducao; 03_trabalhos_relacionados; 07_ameacas_validade

## A09 — Software Vulnerability and Functionality Assessment using LLMs

- Fonte: https://doi.org/10.1145/3643787.3648036
- Evidência: 1–4
- Método: Avaliação de vulnerabilidade e funcionalidade em HumanEval, MBPP e exemplos CWE; julgamento approve/reject.
- Resultado utilizável: Modelos demonstram desempenho distinto em validação funcional e vulnerabilidades; perturbações investigam robustez.
- Limitação: Perturbação de entrada e acurácia não são repetibilidade com entradas idênticas.
- Seções: 03_trabalhos_relacionados

## A10 — DeepCRCEval: Revisiting the Evaluation of Code Review Comment Generation

- Fonte: https://doi.org/10.1007/978-3-031-90900-9_3
- Evidência: 58–64, 76 (volume; impressas 43–49, 61)
- Método: Critérios derivados da literatura e entrevistas; avaliação de comentários com humanos e LLMs.
- Resultado utilizável: Avaliação por critérios de qualidade, categoria, tom e contexto expõe limitações da similaridade textual.
- Limitação: Capítulo específico nos anais; objeto são comentários, não a qualidade real das classes.
- Seções: 03_trabalhos_relacionados

## R34 — ISO/IEC 25010:2023 — Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model

- Fonte: https://www.iso.org/standard/78176.html
- Evidência: Catálogo ISO, Abstract; General information
- Método: Norma internacional de modelo de qualidade de produto, edição 2, novembro de 2023.
- Resultado utilizável: Referencial de características e subcaracterísticas da qualidade do produto.
- Limitação: Catálogo oficial consultado; texto normativo integral não consultado. A rubrica não é uma transcrição nem validação da norma.
- Seções: 02_fundamentacao_teorica

## HK07 — Answering the Call for a Standard Reliability Measure for Coding Data

- Fonte: https://doi.org/10.1080/19312450709336664
- Evidência: PDF p. 6–7
- Método: Fundamentação de medida de confiabilidade e exemplo ordinal, com discussão de bootstrap.
- Resultado utilizável: O alfa atende a diferentes escalas; a escolha da distância e a incerteza devem ser consideradas.
- Limitação: Fora dos portais iniciais; exceção metodológica. O bootstrap por classe usado no estudo não reproduz literalmente o algoritmo de reamostragem de pares apresentado pelos autores.
- Seções: 02_fundamentacao_teorica; 04_metodologia

## REP21 — Reproducibility in Evolutionary Computation

- Fonte: https://doi.org/10.1145/3466624
- Evidência: Manuscrito aceito pp. 5 e 7 (trechos indexados)
- Método: Discussão conceitual de modalidades de reprodução de experimentos.
- Resultado utilizável: Distingue repetibilidade, reprodutibilidade, replicabilidade e generalização; fornece vocabulário para explicitar condições.
- Limitação: Leitura dirigida a trechos disponíveis, não integral; área original é computação evolutiva. Definições do estudo são operacionais.
- Seções: 02_fundamentacao_teorica
