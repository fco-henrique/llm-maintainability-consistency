# Etapa 2.4 — Síntese dos trabalhos relacionados e decisões metodológicas

## 1. Corpus e escopo

Foram examinados os dez trabalhos disponíveis no ZIP, publicados em eventos oficiais entre 2024 e 2026: A01–A10. A10 é um artigo da FASE 2025 inserido em anais Springer (LNCS 15693, pp. 43–64), não um livro monográfico. A11–A13 do levantamento inicial não integram esta síntese porque seus textos não constam do ZIP. A busca é direcionada, não uma revisão sistemática.

## 2. Matriz comparativa

| ID | Objeto | Foco | Relação com a pesquisa |
|---|---|---|---|
| A01 | Código gerado | Não determinismo e ToT | Controle de parâmetros e repetição |
| A02 | Conformidade código–requisitos | Acurácia e efeito do prompt | Julgamento direto e distinção entre acurácia e consistência |
| A03 | Revisões industriais | Aplicação prática | Motivação |
| A04 | Classes Java | Qualidade de código e comparação com SonarQube | Principal trabalho relacionado; variabilidade explicitamente apontada |
| A05 | Estudos empíricos com LLMs | Reprodução de resultados | Artefatos e controle experimental |
| A06 | Pares código–descrição | Consistência semântica via mutações | Definição de consistência e saída curta |
| A07 | Simulação de execução | Coerência, corretude e consistência entre testes | Distinção conceitual |
| A08 | Programas gerados | Repetibilidade bruta e ancorada | Esquema e ambiente controlados |
| A09 | Código e requisitos | Avaliação funcional e segurança | LLM como avaliadora; robustez |
| A10 | Comentários de revisão | Avaliação por critérios | Construção da rubrica |
| Proposta | Unidades Python | Concordância ordinal sob repetição de entrada idêntica | Modularidade, analisabilidade e modificabilidade |

## 3. Lacuna e contribuição propostas

Simões e Venson (A04, 2024, PDF p. 10) identificam a variabilidade de respostas e o custo como limitações da avaliação de qualidade com LLMs. O A05 demonstra dificuldades de reprodução de estudos envolvendo modelos comerciais. A01 e A08 investigam repetibilidade na geração de código; A06 e A07 tratam de outras definições de consistência. A10 fundamenta avaliação por critérios, mas tem comentários de revisão como objeto.

Diante desse corpus, proponho investigar a repetibilidade das classificações ordinais de atributos observáveis de manutenibilidade, atribuídas por uma mesma LLM a uma unidade de código invariável. A contribuição é um experimento exploratório de baixo custo, baseado em rubrica e métricas de concordância. A originalidade global permanece preliminar: a busca não foi exaustiva e não é possível afirmar inexistência de estudos equivalentes.

## 4. Decisões metodológicas

| Decisão proposta | Fundamentação e ressalva |
|---|---|
| Python, 20 unidades de código | Escopo escolhido para viabilidade e diversidade; não derivado como tamanho ótimo da literatura |
| Dois modelos econômicos, cinco repetições independentes | A01, A05 e A08 motivam repetições; cinco é escolha exploratória de baixo custo |
| Modularidade, analisabilidade e modificabilidade | Referência normativa ISO/IEC 25010:2023; avaliar apenas evidências locais, não certificação |
| Escala ordinal 1–5 e rubrica explícita | A04 e A10 motivam classificação estruturada; a rubrica é instrumento próprio |
| JSON contendo somente três notas | A04, A06 e A08 motivam saída estruturada/curta; A02 fornece motivação adicional para julgamento direto |
| Temperatura zero se suportada pelos dois modelos | A01, A04, A08; temperatura zero não garante determinismo |
| Sem histórico, ferramentas, reparos semânticos ou feedback | Controle de condições; preservar divergências naturais |
| Registrar versão do modelo, parâmetros, data, prompt, hash do código, resposta bruta e tokens quando disponíveis | A05 e A08; permitir auditoria |
| Concordância exata entre pares, amplitude, diferença absoluta média e alfa ordinal de Krippendorff | Métricas propostas para a natureza ordinal dos dados; implementação e fundamentação estatística ainda a validar |

### Orçamento experimental

20 unidades × 2 modelos × 5 repetições = 200 chamadas e até 600 notas válidas. Piloto separado: 3 unidades × 2 modelos × 3 repetições = 18 chamadas. Com 800 tokens de entrada e 50 de saída por chamada, consumo ilustrativo de 170.000 tokens no experimento definitivo e 15.300 no piloto; não inclui raciocínio interno, falhas ou novas tentativas. Medir consumo real no piloto. Caso haja restrição, reduzir quantidade de unidades ou modelos antes da coleta definitiva, registrando a mudança. Não misturar respostas piloto e definitivas se o protocolo mudar.

## 5. Questões e interpretação dos resultados

- QP1: qual a concordância intramodelo para a mesma unidade de código? Calcular pares de notas iguais entre as cinco repetições (dez pares possíveis por unidade e atributo), amplitude e diferença absoluta média.
- QP2: como os dois modelos diferem em consistência? Comparar resultados por unidade e atributo, preservando o pareamento; não tratar pares ou repetições como amostras independentes.
- QP3: quais atributos exibem maior variabilidade? Comparar as distribuições por atributo e modelo.

Calcular alfa ordinal separadamente para cada combinação modelo–atributo, tendo unidades de código como itens e repetições como avaliações; se indefinido por ausência de variabilidade, informar explicitamente. Não interpretar alfa como medida de precisão. Sem oráculo de qualidade ou especialistas, não se pretende afirmar que as notas sejam corretas. Registrar respostas inválidas e reportar denominadores efetivos; não substituir avaliações por resultados fabricados ou apagar divergências.

## 6. Texto preliminar para trabalhos relacionados

Simões e Venson (2024) investigaram o emprego de modelos de linguagem na avaliação da qualidade de código-fonte, comparando classificações produzidas por LLMs com indicadores de manutenibilidade do SonarQube em dois projetos Java. Embora tenham identificado potencial para complementar a análise estática, os autores destacaram limitações referentes ao custo, à variabilidade das respostas e às diferenças entre versões dos modelos. A presente pesquisa diferencia-se por investigar diretamente a estabilidade das classificações atribuídas a subcaracterísticas de manutenibilidade, mediante avaliações repetidas de unidades de código idênticas.

Sawadogo et al. (2025) investigaram o não determinismo na geração de código e a utilização de Tree of Thoughts como estratégia de mitigação. Roriz Filho, Jazdi-Motlagh e Lucena Jr. (2026) propuseram contratos de prompt para operacionalizar a repetibilidade no desenvolvimento assistido por LLMs. Diferentemente desses trabalhos, o objeto deste estudo não é o código gerado, mas a concordância entre classificações de qualidade produzidas sob condições controladas.

Angermeir et al. (2026) identificaram dificuldades na reprodução de resultados de estudos empíricos envolvendo LLMs comerciais, incluindo problemas de disponibilidade de artefatos e versões dos modelos. Esses resultados motivam a documentação e preservação dos parâmetros e dados brutos do presente experimento. Lu et al. (2025), por sua vez, propuseram um framework de avaliação de comentários de revisão fundamentado em critérios específicos, incluindo avaliadores humanos e LLMs. Essa abordagem oferece suporte à adoção de critérios explícitos, embora a presente pesquisa não avalie comentários nem pretenda validar as notas mediante especialistas.

## 7. Ameaças à validade

- **Constructo:** avaliações locais não representam necessariamente manutenibilidade do sistema completo; rubrica própria requer piloto.
- **Interna:** alterações de versão e infraestrutura dos modelos podem afetar resultados; fixar configurações, registrar metadados e executar em condições comparáveis.
- **Externa:** amostra pequena, dois modelos e uma linguagem; conclusões exploratórias, restritas às condições analisadas.
- **Conclusão:** escala ordinal, dependência entre repetições e amostra reduzida; reportar métricas descritivas e não inferir superioridade geral a partir de pequenas diferenças.
- **Bibliográfica:** corpus direcionado e extração seletiva; não declarar lacuna universal nem atribuir resultados que os trabalhos não demonstram.

## 8. Próxima etapa — construção do dataset

1. Selecionar cinco repositórios Python públicos e com licença que permita o uso proposto.
2. Fixar commit de cada projeto e registrar URL, licença e SHA.
3. Extrair quatro unidades autocontidas por projeto, preferencialmente classes ou módulos de 30–80 linhas, mantendo contexto suficiente.
4. Excluir testes, código gerado e fragmentos sem contexto. Se possível, usar seleção sistemática ou sorteio com semente fixa dentre unidades elegíveis, com diversidade de complexidade.
5. Registrar ID, caminho original, intervalo de linhas, commit, hash, LOC e complexidade ciclomática (Radon). Essas métricas caracterizam o corpus, não constituem verdade de referência de manutenibilidade.
6. Reservar três unidades adicionais para o piloto, evitando reutilização na coleta definitiva caso o protocolo seja ajustado.

**Estado:** extração direcionada e síntese preliminar concluídas. Dataset, escolha dos modelos, implementação e piloto ainda pendentes. A10 foi validado; os demais artigos do levantamento que não vieram no ZIP não foram analisados nesta etapa.
