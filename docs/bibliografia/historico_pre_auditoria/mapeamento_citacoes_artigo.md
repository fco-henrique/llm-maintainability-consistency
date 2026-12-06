# Plano de citações e argumentação do manuscrito

## Introdução
- Contextualização do uso de LLMs na engenharia de software: `R01,R03,A03,R05`.
- Avaliação de qualidade além da correção funcional, relevância da manutenibilidade: `R02,R06,R08,R09`.
- Problema de variabilidade e lacuna delimitada ao corpus levantado: `R13,A04,A05`.
- Contribuição própria: estudo exploratório com 20 classes Python, duas configurações modelo+CLI, cinco repetições e três atributos. Não alegar primazia absoluta.

## Fundamentação teórica
- LLMs para código, prompts e avaliação: `R01,R03,R04,R17,R21`.
- Manutenibilidade: `R34,R06,R08,R09,R10,R22,R23`; esclarecer modularidade, analisabilidade e modificabilidade como três subcaracterísticas selecionadas; não afirmar que a rubrica é prescrita pela ISO.
- Consistência, confiabilidade e corretude: `R13,R15,R35`; explicar a dependência de frequências marginais no alfa ordinal e a diferença entre concordância e validade.

## Trabalhos relacionados
- Não determinismo e repetibilidade: `R13,A01,A05,R16,R12`.
- Consistência semântica (outro construto): `R14,R15,R26`.
- Avaliação de código e manutenibilidade: `A04,R20,R07,R06,R24`.
- Julgamento automatizado e limitações: `A02,R19,A09,R18,R21,A10,A03`. A02/R19 são publicações relacionadas; não contar como confirmação independente.
- Lacuna delimitada: A04 é o estudo mais próximo, mas a pesquisa atual mede diretamente concordância ordinal de repetições com entradas invariáveis em classes Python, sem oráculo externo.

## Metodologia
- Diretrizes experimentais e documentação: `R11,A05,R16,R04`.
- Modelo de qualidade: `R34`; rubrica própria, escala ordinal de 1 a 5, três dimensões.
- Concordância e alfa: `R35`; a fórmula implementada está em `consolidacao_etapa7/reproduzir.py`, função `alpha`. Não afirmar que executamos o bootstrap discutido pela referência.
- Fonte primária para desenho: protocolo experimental, protocolo do dataset, prompt, config, registros. Não usar citações externas para afirmar procedimentos próprios.

## Resultados
- Fontes primárias: banco SQLite, CSVs e relatório da etapa 7; não adicionar citações de terceiros aos números próprios.
- Piloto separado, 200 avaliações e 600 classificações válidas, 12 normalizações Markdown. Concordância exata por atributo, alfa ordinal, amplitude, distância, distribuição e concordância cruzada.
- Análise estrutural exploratória, por classe (n=20), sem inferência causal e sem tratar pares como independentes.

## Discussão
- Variabilidade com instruções constantes: `R13,A01,R12,R16,A05`.
- Acurácia e estabilidade não equivalem: `R15,R17,A04,R18,R20,A02,R19`.
- Manutenção e revisão humana: `R07,R24,R25,R06`; não extrapolar resultados de reparo para julgamento ordinal.
- Contexto e proxies: `R10,R26,R09`; nossas correlações exploratórias não demonstram ausência de relação na população.

## Ameaças à validade
- Diferenças entre CLIs, opacidade de roteamento e mudanças de serviços: `R11,A05`.
- Ausência de referência humana: `R17,R18,R11`; a estabilidade não valida a qualidade das notas.
- Contexto de classe isolada: `R25,R26`; generalização limitada e métricas estruturais incompletas.
- Coeficientes e distribuição: `R35`; evitar limiar rígido de confiabilidade, não declarar superioridade estatística.

## Conclusão e trabalhos futuros
Sintetizar achados próprios, sugerir amostra mais ampla, modelos abertos, validação humana, repetição temporal e contexto arquitetural. Não introduzir literatura ou resultados novos nesta seção.

## Disponibilidade de Artefatos / Utilização de Inteligência Artificial
Seções não numeradas ao fim; disponibilidade imediatamente após conclusão. URL de artefatos pendente; não publicar conversas de apoio nem PDFs de terceiros com direitos restritos. Declaração IA conforme respostas do autor, revisada depois da revisão humana efetiva.
