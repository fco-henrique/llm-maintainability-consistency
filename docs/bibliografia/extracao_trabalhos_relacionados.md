# Etapa 2.3 — Fichamento dos trabalhos relacionados

**Pesquisa:** Uma Análise Empírica da Consistência de Modelos de Linguagem de Grande Escala na Avaliação da Manutenibilidade de Código.

**Corpus:** dez PDFs do arquivo `trabalhos-relacionados.zip`. Os números de página abaixo são posições no PDF (iniciando em 1), salvo indicação contrária. Fichamento direcionado ao objetivo da pesquisa, baseado no texto extraído dos artigos e nas seções metodológicas, resultados e conclusões pertinentes; não constitui reprodução dos experimentos. Dados não recuperados nesta extração não devem ser presumidos.

## A01 — Revisiting the Non-Determinism of Code Generation by the GPT-3.5 Large Language Model

- **Autores:** Salimata Sawadogo, Aminata Sabane, Rodrique Kafando, Abdoul Kader Kabore e Tegawendé F. Bissyande.
- **Evento:** SANER 2025. [DOI](https://doi.org/10.1109/SANER64311.2025.00012).
- **Objetivo:** investigar Tree of Thoughts (ToT) como estratégia de redução do não determinismo na geração de código.
- **Método e dados:** GPT-3.5 Turbo; 829 problemas de CodeContests, APPS e HumanEval. Comparação de similaridade estrutural, sintática e comportamento dos programas; variação de temperatura 0, 1 e 2 no APPS, por restrição financeira. Métricas incluem taxa de testes aprovados, OER, TreeDiff e UnifiedDiff.
- **Resultados:** ToT reduziu inconsistências, mas a variabilidade semântica permaneceu um desafio, particularmente em HumanEval. Temperatura elevada prejudicou o desempenho no APPS.
- **Limitações:** um modelo; custo restringiu a análise de temperatura; resultados dependentes do benchmark.
- **Aplicação:** justificar repetições e fixação de parâmetros. Não adotar ToT: nosso objeto são notas de qualidade, não geração de programas.
- **Evidências:** PDF pp. 1, 4–9, especialmente metodologia e conclusão.

## A02 — Uncovering Systematic Failures of LLMs in Verifying Code Against Natural Language Specifications

- **Autores:** Haolin Jin e Huaming Chen.
- **Evento:** ASE 2025. [Publicação](https://ieeexplore.ieee.org/document/11334374).
- **Objetivo:** investigar se LLMs reconhecem implementações corretas diante de requisitos em linguagem natural.
- **Método:** julgamentos de conformidade com prompts unificados e diferentes níveis de exigência de explicação e correção; avaliação contra rótulos de referência. Entre os modelos discutidos estão GPT-4o, Gemini e Claude.
- **Métricas:** Requirement-Conformance Recognition Rate (RCRR), falsos negativos e análise das justificativas.
- **Resultados:** modelos frequentemente rejeitam implementações corretas; prompts exigindo julgamento, explicação e reparo produziram reduções de acurácia de aproximadamente 20% a 40% em relação a prompts mais simples em condições analisadas.
- **Aplicação:** motivar prompt curto, julgamento direto e distinção entre precisão e consistência. O trabalho não estabelece que prompts curtos tornam classificações de manutenibilidade mais consistentes.
- **Evidências:** PDF pp. 1–4, seções II–V.

## A03 — Automated Code Review Using Large Language Models at Ericsson: An Experience Report

- **Autores (identificação inicial):** Shweta Ramesh, Joy Bose, Hamender Singh, Ak Raghavan, Sujoy Roy Chowdhury et al.
- **Evento:** ICSME 2025. [Publicação](https://ieeexplore.ieee.org/document/11186082).
- **Objetivo:** investigar revisão automatizada de código em ambiente industrial.
- **Método:** revisão com LLMs apoiada por análise estática e enriquecimento de contexto; avaliação de revisões de trechos de projetos Ericsson por especialistas, incluindo comparações pareadas.
- **Resultados:** apresenta uma abordagem relativamente leve, sem treinamento adicional dispendioso, e uma agenda de investigação para aprimorar a aplicação industrial.
- **Limitações:** contexto organizacional específico; pesquisa em andamento; não fornece evidência direta de repetibilidade de notas ordinais.
- **Aplicação:** motivação prática para estudar confiabilidade de avaliações automatizadas; referência complementar.
- **Evidências:** PDF pp. 1–3, 5 (conclusão e agenda).

## A04 — Evaluating Source Code Quality with Large Language Models: a comparative study

- **Autores:** Igor Regis da Silva Simões e Elaine Venson.
- **Evento:** SBQS 2024. [DOI](https://doi.org/10.1145/3701625.3701650).
- **Objetivo:** avaliar o uso de LLMs para mensurar qualidade de código e comparar os resultados com SonarQube.
- **Dataset:** 644 classes Java do Quarkus e 997 do Shattered Pixel Dungeon (1.641 no total); projetos com ratings de manutenibilidade A e B, respectivamente.
- **Modelos:** GPT-3.5 Turbo como modelo principal; comparação adicional com GPT-4o.
- **Configuração:** zero-shot, JSON, temperatura 0, limite de saída de 120 tokens.
- **Métricas:** correlação de Spearman, média, moda, desvio padrão, mediana, outliers e distribuição de ratings/scores.
- **Resultados:** LLMs conseguem atribuir scores de qualidade, mas sua avaliação não é equivalente ao rating de manutenibilidade do SonarQube, que considera custo de remediação. A versão GPT-4o apresentou resultados divergentes da versão anterior e do SonarQube. Os autores levantam a hipótese de que a LLM privilegia legibilidade/qualidade atual.
- **Limitações:** dois projetos Java, janela de contexto, custos, dependência do modelo e do prompt, variabilidade de respostas. A discussão e a conclusão indicam necessidade de novos estudos sobre custo e variabilidade.
- **Aplicação:** principal trabalho relacionado. Nossa contribuição proposta é medir diretamente a concordância entre avaliações repetidas de três subcaracterísticas de manutenibilidade, em Python, sem usar SonarQube como oráculo. Não foi identificado, nas seções metodológicas examinadas, um desenho equivalente ao nosso de cinco repetições independentes por unidade e atributo.
- **Evidências:** PDF pp. 3–5 (metodologia), p. 10 (limitações e conclusão).

## A05 — Reflections on the Reproducibility of Commercial LLM Performance in Empirical Software Engineering Studies

- **Autores:** Florian Angermeir, Maximilian Amougou, Mark Kreitz, Andreas Bauer, Matthias Linhuber, Davide Fucci, Fabiola Moyon, Daniel Mendez e Tony Gorschek.
- **Evento:** ICSE 2026. [DOI](https://doi.org/10.1145/3744916.3773207).
- **Objetivo:** examinar a reprodutibilidade de estudos empíricos de Engenharia de Software com LLMs comerciais.
- **Corpus e método:** revisão de 85 artigos do ICSE e ASE 2024; 69 usavam OpenAI, 18 tinham artefatos e pareciam elegíveis, cinco puderam ser efetivamente executados para tentativa de reprodução. Até 30 repetições por estudo.
- **Resultados:** nenhuma reprodução integral; duas parciais e três divergentes. Problemas incluem artefatos incompletos, dependências, código e versões de modelos descontinuadas.
- **Limitações:** cinco estudos executáveis; número de repetições limitado pela viabilidade; não foi possível estabelecer fatores positivos de reprodução de forma conclusiva.
- **Aplicação:** documentar versões, prompts, parâmetros, dependências, resultados brutos e erros; distinguir repetibilidade intramodelo de reprodução posterior por terceiros. Cinco repetições propostas são uma escolha exploratória, não uma recomendação derivada do artigo.
- **Evidências:** PDF pp. 1, 4–5, 10–11.

## A06 — Mutation-based Consistency Testing for Evaluating the Code Understanding Capability of LLMs

- **Autores:** Ziyu Li e Donghwan Shin.
- **Evento:** CAIN 2024. [DOI](https://doi.org/10.1145/3644815.3644946).
- **Objetivo:** avaliar compreensão semântica de código mediante pares de código e descrição tornados inconsistentes por mutações.
- **Dataset:** HumanEval-X, 164 problemas, seis linguagens (Python, C++, Java, Go, JavaScript e Rust).
- **Modelos e configuração:** GPT-3.5 e GPT-4; temperatura 0,2; saída de um token para julgamento; comparação zero-shot/one-shot; quatro operadores de mutação.
- **Métricas e resultados:** desempenho de classificação varia por operador e linguagem; GPT-4 supera GPT-3.5; exemplos one-shot melhoram resultados em determinadas condições. Análise adicional por árvore de classificação.
- **Limitações:** benchmark e operadores selecionados, validade dos scripts; o conceito de consistência é conformidade semântica entre artefatos, não repetição de notas com entradas idênticas.
- **Aplicação:** justificar saída curta e distinguir definições de consistência.
- **Evidências:** PDF pp. 1, 5–9.

## A07 — Assessing Coherency and Consistency of Code Execution Reasoning by Large Language Models

- **Autores:** Changshu Liu, Yang Chen e Reyhaneh Jabbarvand.
- **Evento:** ICSE 2026. [DOI](https://doi.org/10.1145/3744916.3773272).
- **Objetivo:** avaliar simulação da execução de código, diferenciando corretude, coerência lógica e consistência entre testes.
- **Método:** Code Execution Simulation (CES), 16 modelos, incluindo três modelos de raciocínio; HumanEval; comparação de testes com cobertura de caminhos primos iguais ou diferentes e tarefas de bugs.
- **Resultados:** 81,42% de simulações coerentes no HumanEval; destas, 46,92% geraram saídas corretas. Consistência de raciocínio predominantemente aleatória (48,87%) ou fraca (45,37%).
- **Limitações para nossa aplicação:** consistência entre casos de teste distintos não equivale a concordância entre chamadas idênticas; as métricas CES não serão transplantadas diretamente.
- **Aplicação:** sustentar a distinção conceitual entre consistência e corretude.
- **Evidências:** PDF p. 1 (resumo e identificação do método).

## A08 — Skyt: Prompt Contracts for Software Repeatability in LLM-Assisted Development

- **Autores:** Heitor Roriz Filho, Nasser Jazdi-Motlagh e Vicente Lucena Jr.
- **Evento:** MSR 2026. [DOI](https://doi.org/10.1145/3793302.3793318).
- **Objetivo:** operacionalizar repetibilidade mediante contratos de prompt e ambiente fixado.
- **Método:** 15 tarefas, GPT-4o-mini, GPT-4o e Claude Sonnet 4.5; cinco temperaturas (0, 0,3, 0,5, 0,7, 1); 20 execuções por configuração, total de 4.500 amostras. Validação por esquema e reparo limitado.
- **Métricas:** repetibilidade bruta (igualdade de bytes), repetibilidade ancorada antes/depois do reparo, delta de resgate, cobertura e intervalos de confiança.
- **Resultados:** contratos e reparos melhoraram a repetibilidade ancorada; o delta de resgate chegou a 1,00 em variantes de conformidade estrita e 0,95 em tarefas-base.
- **Limitações para nossa aplicação:** reparos e normalização semântica podem ocultar variabilidade original; o estudo é de geração de código.
- **Aplicação:** fixar esquema JSON e parâmetros; não reparar notas divergentes nem confundir igualdade textual com concordância das classificações.
- **Evidências:** PDF pp. 1–5, 6 (conclusão).

## A09 — Software Vulnerability and Functionality Assessment using LLMs

- **Autores:** Rasmus Ingemann Tuffveson Jensen, Vali Tawosi e Salwa Alamir.
- **Evento:** NLBSE 2024. [DOI](https://doi.org/10.1145/3643787.3648036).
- **Objetivo:** avaliar LLMs na identificação de vulnerabilidades e validação funcional de código.
- **Dataset:** HumanEval, MBPP e exemplos CWE.
- **Modelos:** famílias Dolly, Falcon, Llama e GPT, incluindo Text-davinci-003, GPT-3.5-turbo e GPT-4.
- **Método:** zero-shot e chain-of-thought; dez execuções com perturbações de entrada para testar robustez; classificação approve/reject.
- **Métricas:** acurácia, F1 e taxa de associação de descrições a vulnerabilidades CWE.
- **Resultados:** modelos proprietários superaram modelos abertos menores; Text-davinci-003 obteve 95,6% de acurácia e F1 de 37,9% na detecção de vulnerabilidades; GPT-4 atingiu 88,7% de acurácia e 88,2% de F1 na validação funcional. 36,7% das descrições geradas puderam ser associadas a vulnerabilidades CWE verdadeiras.
- **Aplicação:** fundamentar LLMs como avaliadoras; distinguir robustez a perturbações de repetibilidade com entrada invariável e acurácia de concordância.
- **Evidências:** PDF pp. 1–4.

## A10 — DeepCRCEval: Revisiting the Evaluation of Code Review Comment Generation

- **Autores:** Junyi Lu, Xiaojia Li, Zihan Hua, Lei Yu, Shiqi Cheng, Li Yang, Fengjun Zhang e Chun Zuo.
- **Evento:** FASE 2025, LNCS 15693, pp. 43–64. [DOI](https://doi.org/10.1007/978-3-031-90900-9_3).
- **Validação:** arquivo `978-3-031-90900-9.pdf` é o volume de anais; artigo individual inicia na p. 58 e termina na p. 79 do PDF.
- **Objetivo:** reavaliar métricas de geração de comentários de revisão de código, substituindo dependência exclusiva de similaridade textual por avaliação orientada a critérios relevantes.
- **Método:** critérios derivados de literatura e entrevistas; framework DeepCRCEval combina avaliadores humanos e LLMs; baseline LLM-Reviewer emprega few-shot; análise de qualidade, categoria, tom e contexto dos comentários.
- **Resultados:** menos de 10% dos comentários de benchmark foram considerados de alta qualidade para automação; incorporação de avaliadores LLM reduziu tempo em 88,78% e custo em 90,32%, nas condições relatadas.
- **Aplicação:** fundamentar rubrica explícita e avaliação orientada por critérios. Não implica validade automática da nossa rubrica, pois os objetos avaliados são diferentes e não adotaremos avaliação humana de referência no desenho inicial.
- **Evidências:** PDF pp. 58–64, 76; paginação impressa do artigo: 43–49, 61.

## Pendências de extração

A quantidade exata de repetições do A01 e parâmetros completos de todos os estudos não foram consolidados neste fichamento. Não utilizar valores ausentes como evidência de que os autores omitiram tais informações. Antes de citar detalhes adicionais, conferir tabelas e seções correspondentes nos PDFs. A leitura direcionada não substitui uma revisão sistemática exaustiva.
