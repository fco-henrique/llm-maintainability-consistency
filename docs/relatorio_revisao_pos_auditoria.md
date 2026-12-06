# Relatório de revisão pós-auditoria — 06/12/2026

A revisão preservou os 200 registros definitivos, 18 do piloto e a configuração experimental. Não houve nova coleta. O parecer externo identificou problemas de interpretação, incerteza, transparência e editorial, sem contestar os números centrais. Este relatório responde aos pontos do parecer sem redistribuir o documento externo identificável.

| Tema | Resposta | Localização |
|---|---|---|
| F03/F04, M1 | 405 de 471 discordâncias favorecem nota maior no Gemini; separar diferença de nível e ordenação. Spearman 0,720/0,936/0,626; medianas coincidentes 12/17/12. | Resumo, resultados, discussão, conclusão; `reanalise_pos_auditoria/resultados/intermodelo_direcao.csv` |
| M2 | Análises intermodelo, estruturais e novas medidas rotuladas exploratórias, definidas depois da coleta; QPs preservadas. | Metodologia e adendo |
| F23, M3 | ICs percentis pareados por classe para C, alfa e diferenças; todos os ICs das diferenças incluem zero. IC por projeto como sensibilidade. | Tabelas 3–5, `intramodelo_ic.csv`, `diferencas_ic.csv`, `bootstrap_projeto.csv` |
| F27, M9/M13 | ICs bootstrap estruturais, alfa nominal e intervalar, dependência de classes e atributos; não se exclui associação relevante. | Resultados e ameaças; `estrutural_ic.csv`, `sensibilidade_alfa.csv` |
| F30–32 | ISO como Norma Internacional; rubrica local e texto integral da norma não consultado; Hayes/Krippendorff e López-Ibáñez et al. substituem duas fontes. | Fundamentação, BibTeX, matriz e adendo bibliográfico |
| F07/F11/F13–21, M5–8 | Seleções determinísticas, mudanças de acesso/identificador, política never, ferramentas disponíveis, cache, janela de coleta, migração de cinco registros em desvio explícito, registros públicos reconstruídos. | Metodologia, resultados, adendo experimental |
| M4 | Analisabilidade percebida, sobreposição entre MOD/MFI, ausência de validação humana, 93 grupos constantes e compressão da escala. | Fundamentação, resultados, ameaças |
| F34–36/F40/F41/F44 | Interpretações corrigidas e critérios efetivos da segunda busca documentados sem reescrever o histórico. | Trabalhos relacionados, discussão, ameaças, adendo bibliográfico |
| Referências | 35 entradas atuais, 35 citadas; nome de autor e páginas/fascículos corrigidos. | `docs/bibliografia/` |
| F43 | Declaração de ChatGPT, texto inicial, scripts, análises e parecer externo gerado por IA, com responsabilidade dos autores. Identificar a ferramenta do parecer antes da submissão. | Utilização de IA |
| F42/M12 | Pacote local reconstruído sem `.git`; diretório `consolidacao_etapa7/` mantido e comandos consistentes. Artigo em modo anônimo. | README, PUBLICACAO.md, ANONIMIZACAO.md |
| Limite editorial | Template original; 9 páginas totais, conteúdo 1–8 e referências 8–9. | PDF revisado |

## Novos resultados

O bootstrap por classe preserva os dois modelos e os atributos em cada sorteio; 4.000 réplicas, semente 20261206. As diferenças de alfa Gemini–GPT são 0,022 [-0,120; 0,196], 0,136 [-0,056; 0,395] e 0,095 [-0,163; 0,462]. A amplitude de até um ponto torna D = 1 − C nesta amostra, e a amplitude média corresponde à proporção de classes variáveis. A sensibilidade por projeto utiliza apenas cinco blocos; não suporta generalização probabilística. As pequenas diferenças de IC em relação ao parecer refletem implementação de reamostragem. A análise estrutural emprega ICs bootstrap em vez de Fisher. Testes de permutação e Wilcoxon adicionais não foram incorporados para evitar ampliar a inferência pós-coleta; Kendall tau-b foi calculado como sensibilidade descritiva.

## Pendências externas e limites

- O ZIP local entregue anteriormente não continha `.git` e usava `consolidacao_etapa7/`; a auditoria analisou outra organização. O pacote v1.2 mantém caminhos consistentes; não se verifica automaticamente a versão externa.
- O endereço anônimo abre a interface, mas não foi possível confirmar a listagem/download remoto. Atualizar o repositório e a URL do manuscrito após validação; remover a ressalva somente quando a versão revisada estiver realmente acessível. Não reutilizar nome identificável do repositório de desenvolvimento, nem copiar `.git`.
- Direitos sobre respostas e metadados continuam sujeitos aos termos aplicáveis; não se concede licença ampla de logs de terceiros. Ver LICENCAS.md. Manter a versão local em revisão privada até decisão dos responsáveis.
- As duas novas fontes foram verificadas por metadados oficiais e leitura dirigida de trechos relevantes; não foi feita nova auditoria independente de retratações ou leitura integral de todas as referências. A norma integral não foi consultada.
- A nova auditoria independente e aprovação dos autores da versão final ainda são necessárias. Não se realizou submissão nem publicação externa.
