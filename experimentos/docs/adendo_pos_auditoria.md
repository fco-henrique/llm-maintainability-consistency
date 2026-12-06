# Adendo de transparência e análises pós-coleta — 06/12/2026

## Histórico experimental

O protocolo experimental e o adendo pós-piloto originais são preservados. A regra inicial previa reiniciar o piloto quando o instrumento fosse alterado. Na execução, houve cinco registros sob o fingerprint anterior `b2ac4a310fa41080000645580b8c3eb80016a4777275ccaff9abf75d34230897`. A alteração do parser permitiu retirar um único bloco Markdown integral sem modificar as notas. Cinco registros foram migrados e um registro inválido por formato foi recuperado offline. Isso constitui desvio procedimental explícito, justificado por não alterar a tarefa, os prompts, a rubrica ou a configuração de geração. O backup pré-normalização é preservado na versão sanitizada. O piloto (18 avaliações) não integra a coleta definitiva.

Tentativas por API e configurações anteriores não integraram o definitivo (HTTP 400/429, identificador gpt-5.4-mini não suportado e incompatibilidade do Gemini CLI 0.72.0); registros dessas etapas iniciais não estão integralmente disponíveis no pacote. O instrumento definitivo permaneceu congelado, com fingerprint `1ad0ec43fbf594215914e547424164ab0c6881ef65febe1e8d446355a1492d63`. A coleta ocorreu em 06/12/2026, de 03:19:42 a 03:50:53 UTC, em lotes, com semente 20261205.

## Controles e limitações

A política `never` do Codex não desativa execução de comandos em sandbox. As 100 sessões Antigravity expuseram 60 ferramentas, incluindo `search_web`, que não estava integralmente coberta pelas negações. Os testes de isolamento demonstraram execução de busca web, não observada na coleta válida. Cache reportado em 100 sessões Gemini e 93 GPT; ambos reportaram zero tokens de raciocínio/ thinking. Isso não demonstra ausência de processamento interno nem reutilização de conversas. As categorias comerciais diferem: Sol é posicionado como eficiente de uso cotidiano; Carbon, como modelo de fronteira. Não se conclui equivalência de modelos ou de esforço. Anúncios: https://openai.com/index/introducing-gpt-6-2-astra-sol/ e https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/.

## Análises posteriores à coleta

A concordância intermodelo e as associações estruturais foram acrescentadas na consolidação após a coleta, não fazem parte das hipóteses confirmatórias. Após a auditoria, acrescentaram-se direção de discordâncias, diferenças assinadas, correlações de ordenação, medianas, ICs percentis bootstrap pareados por classe (4.000 réplicas, semente 20261206), sensibilidade ao agrupamento por projeto e à métrica de distância do alfa. Os dados, regras de coleta, prompts, notas, fingerprint e QPs originais não foram alterados. Ver `../../reanalise_pos_auditoria/` para código e resultados. Os ICs são exploratórios; a amostra não é probabilística e os cinco projetos não sustentam generalização ampla.
