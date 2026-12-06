# Relatório de consolidação dos resultados — Etapa 7

**Pesquisa:** Uma análise empírica da consistência de modelos de linguagem de grande escala na avaliação da manutenibilidade de código.

**Natureza:** estudo empírico exploratório; unidade de análise: classe Python. Este relatório subsidia a redação do artigo e não substitui o protocolo experimental.

## 1. Fontes e rastreabilidade

Foram utilizados `definitivo_resultados.zip` (SQLite, JSONL e tabelas originais), `metadata(1).csv` e `manifest.json`. O script `reproduzir.py` reprocessa localmente essas fontes, sem consultar modelos, sem alterar a coleta e sem depender dos gráficos anteriores. Os hashes SHA-256 dos insumos estão em `resultados/audit.json`.

## 2. Integridade e desenho

A auditoria confirmou 200 registros reais válidos, correspondência integral entre SQLite e JSONL, 200 identificadores distintos de sessão, cinco repetições por combinação classe-modelo, 600 notas inteiras de 1 a 5, hash de prompt único por classe, fingerprint único e ausência de eventos observados de ferramentas. As respostas brutas conferem com as notas armazenadas. As seis linhas do resumo original conferem com o recálculo das métricas. Doze respostas Gemini foram normalizadas pela remoção exclusiva de delimitadores Markdown; nenhuma GPT. Não se comprova isolamento absoluto. O modelo informado pelo Codex não é confirmado independentemente pelo registro. Configurações: Gemini 4 Carbon Low (Antigravity 1.5.23) e GPT-6.2 Sol (Codex 0.172.0).

O dataset definitivo contém 20 classes de cinco projetos: Click 8.1.8, HTTPX 0.28.1, Packaging 25.0, Jinja2 3.1.6 e Pygments 2.20.0, quatro por projeto. As três classes piloto não integram estes resultados. As métricas estruturais são linhas físicas e nós de ramificação na AST, não complexidade ciclomática. O protocolo de isolamento registra restrições e monitoramento, não garantia de ausência de ferramentas internas.

## 3. Método de análise

Para cada classe, modelo e atributo, cinco notas geram dez pares não ordenados. A concordância exata é a proporção de pares iguais; a amplitude é máximo menos mínimo; a distância absoluta média é a média de |x−y|. Agregam-se as 20 classes com pesos iguais. O alfa de Krippendorff ordinal utiliza matriz de coincidências e distância ordinal ponderada pelas frequências marginais: α = 1 − D_o/D_e. Se a discordância esperada for zero, alfa é indefinido. A comparação intermodelo usa 25 pares cruzados por classe e atributo, sem parear sessões por ordem. Esses pares não são independentes. As médias numéricas das notas ordinais são apenas resumos descritivos, complementados pelas frequências. Spearman utiliza 20 classes e concordância média como desfecho, com valores-p exploratórios, sem ajuste para agrupamento por projeto ou comparações múltiplas.

## 4. Consistência intramodelo (análise principal)

| Modelo | Atributo | Concordância | Amplitude média | Distância média | Alfa ordinal |
|---|---|---:|---:|---:|---:|
| Gemini | Modularidade | 86% | 0,25 | 0,14 | 0,8852 |
| Gemini | Analisabilidade | 96% | 0,10 | 0,04 | 0,9537 |
| Gemini | Modificabilidade | 86% | 0,30 | 0,14 | 0,8372 |
| GPT | Modularidade | 90% | 0,20 | 0,10 | 0,8637 |
| GPT | Analisabilidade | 90% | 0,20 | 0,10 | 0,8173 |
| GPT | Modificabilidade | 86% | 0,30 | 0,14 | 0,7418 |

A concordância média foi 89,33% para Gemini e 88,67% para GPT. Nenhum modelo alcançou 100% em qualquer atributo agregado, mas a amplitude máxima intramodelo foi um ponto. A diferença geral de 0,67 ponto percentual não sustenta superioridade estatística. Gemini apresentou alfa maior nos três atributos; GPT apresentou concordância exata maior em modularidade. Não há contradição: alfa depende da discordância esperada e da distribuição marginal. Não se devem interpretar diferenças de alfa como diferenças significativas sem procedimento inferencial específico.

![Comparação intra e intermodelo](resultados/01_concordancia_intra_inter.png)

![Alfa ordinal](resultados/02_alfa_ordinal.png)

## 5. Concordância intermodelo (análise complementar)

| Atributo | Pares iguais/total | Concordância | Distância média |
|---|---:|---:|---:|
| Modularidade | 323/500 | 64,60% | 0,354 |
| Analisabilidade | 435/500 | 87,00% | 0,130 |
| Modificabilidade | 271/500 | 54,20% | 0,460 |
| Total | 1029/1500 | 68,60% | 0,315 |

A estabilidade de cada modelo não implica concordância entre modelos. Modificabilidade apresenta a menor concordância cruzada; a distância máxima intermodelo é dois pontos nesse atributo. Os pares são dependentes e os percentuais são descritivos.

## 6. Distribuição das notas

| Nota | Gemini | GPT | Total |
|---|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 1 |
| 3 | 27 | 34 | 61 |
| 4 | 141 | 192 | 333 |
| 5 | 132 | 73 | 205 |

As notas 4 e 5 representam 538/600 (89,67%). Gemini obteve médias 4,52; 4,42; 4,11 e GPT 4,27; 4,29; 3,81, respectivamente em modularidade, analisabilidade e modificabilidade. Isso caracteriza diferença de tendência de classificação, não acurácia nem viés comprovado em relação à qualidade real. Não há padrão-ouro humano.

![Distribuição das notas](resultados/03_distribuicao.png)

## 7. Análise estrutural (exploratória)

| Projeto | Gemini | GPT | Geral |
|---|---:|---:|---:|
| Click | 83,33% | 88,33% | 85,83% |
| HTTPX | 100% | 91,67% | 95,83% |
| Packaging | 81,67% | 83,33% | 82,50% |
| Jinja2 | 91,67% | 88,33% | 90,00% |
| Pygments | 90,00% | 91,67% | 90,83% |

A concordância global por classe variou entre 76,67% e 100%; D06, D07, D15 e D17 tiveram concordância integral nos dois modelos e três atributos. O resultado por projeto não caracteriza a qualidade de seus códigos em geral.

| Métrica | Spearman geral | Valor-p exploratório |
|---|---:|---:|
| Linhas físicas | −0,1599 | 0,5007 |
| Nós de ramificação AST | −0,0283 | 0,9058 |

Não se identificou associação monotônica relevante nesta amostra. Isso não demonstra ausência de associação na população. Classes de tamanho semelhante podem apresentar estabilidade distinta. A seleção por estrato não revelou tendência monotônica de consistência com o crescimento das métricas estruturais. Dados completos em `classes.csv`, `projects.csv`, `quartiles.csv`, `spearman.csv`.

![Mapa de consistência por classe](resultados/04_mapa_classes.png)

![Associações estruturais](resultados/05_associacao_estrutural.png)

## 8. Discussão e ameaças à validade

- Interna: diferenças de contexto interno, roteamento, parâmetros e ferramentas dos CLIs; sessões distintas não garantem ausência de cache ou contexto interno. A configuração externa completa não está coberta pelo fingerprint. O estudo compara configurações modelo+CLI.
- Construto: julgamento ordinal de três atributos em classes isoladas; ausência de referência humana impede inferência de corretude; linhas físicas e ramificações não representam toda a complexidade ou manutenibilidade.
- Externa: dois modelos, linguagem Python, vinte classes e cinco projetos; não generalizar para outras linguagens, modelos ou sistemas completos.
- Conclusão: dependência entre pares e agrupamento por projeto; concentração em notas altas; comparações descritivas sem inferência de superioridade; correlações exploratórias e baixa potência amostral.
- Reprodutibilidade: serviços remotos podem mudar; versão CLI e identificador solicitado não fixam pesos do modelo. Os dados permitem reproduzir a análise, não garantir respostas idênticas em novas chamadas.

## 9. Plano editorial

Priorizar Figura 1 (comparação intra/intermodelo), Figura 2 (alfa ordinal) e Figura 3 (distribuição de notas), acompanhadas pela tabela da seção 4. O mapa por classe e o gráfico estrutural podem compor material suplementar, ou entrar no artigo se houver espaço e questão de pesquisa correspondente. Não usar o piloto como parte da amostra definitiva. Não inferir precisão, qualidade real do código ou superioridade estatística. O principal achado é a distinção entre estabilidade intramodelo e concordância intermodelo, sob as condições observadas.

## 10. Conclusão operacional

Etapa 7 concluída para o escopo originalmente proposto. Os resultados foram recalculados offline. Não há necessidade de novas chamadas aos modelos para esta análise. A próxima etapa é redigir o artigo, mantendo a distinção entre análises principais e complementares e vinculando a discussão aos trabalhos relacionados efetivamente consultados. O relatório não substitui a revisão final do protocolo e das referências bibliográficas.
