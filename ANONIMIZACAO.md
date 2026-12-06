# Registro de anonimização e integridade

A versão preparada foi reconstruída a partir dos arquivos de coleta e do instrumento disponíveis. Os originais não foram modificados. Os bancos SQLite publicados foram criados novamente, em vez de editar páginas dos bancos originais, para evitar deixar resíduos de registros não anonimizados.

Transformações aplicadas aos registros do piloto, definitivo, backup pré-normalização e diagnósticos:

- Substituição do nome de usuário local em caminhos Windows por `ANON_USER`.
- Substituição dos sufixos aleatórios dos diretórios temporários por identificadores genéricos consistentes.
- Substituição dos identificadores reais de sessão (`thread_id`, `conversation_id`) por UUIDs fictícios consistentes entre arquivos e dentro dos eventos.
- Reserialização do NDJSON, preservando sequência e campos de eventos. O SQLite e JSONL foram reconstruídos de forma correspondente.

As notas, identificadores experimentais, estados, datas/horas, versões de CLI, uso reportado, hashes dos prompts, fingerprint e demais informações analíticas foram preservados. Os canários diagnósticos sintéticos foram preservados. O código de coleta, configuração, prompt e dataset permaneceram byte a byte idênticos ao instrumento final. Não se trata de logs brutos byte a byte idênticos aos originais; são cópias sanitizadas.

Verificações executadas: integridade SQLite, correspondência original SQLite/JSONL, revalidação dos 218 registros finais pelo parser original, planejamento, 15 testes, validação do dataset e recálculo independente das nove tabelas. Os hashes dos arquivos originais usados na análise anterior estão em `consolidacao_etapa7/resultados/audit_original.json`; `audit.json` registra os hashes da entrada anonimizada atual. Não confundir esses hashes com o fingerprint experimental.

A remoção foi direcionada aos identificadores encontrados nos registros e não constitui certificação formal de anonimato. Datas e horários foram mantidos por sua utilidade metodológica; se o evento exigir anonimato mais estrito, revisar possíveis riscos de associação. Antes de publicar, revisar também os documentos, arquivos binários, metadados e eventual histórico Git. Não subir os arquivos originais ou conversas de apoio.

## Revisão v1.2

A versão local não inclui `.git`, PDFs de artigos de terceiros, parecer externo identificável ou conversas de apoio. Foram preservadas as entradas sanitizadas do instrumento e os dados. O PDF do artigo deve ser compilado no projeto anônimo separado; não copiar a versão nominal ao repositório. O acesso à versão efetivamente publicada e os riscos de identificação por nome do repositório ainda dependem de conferência externa.
