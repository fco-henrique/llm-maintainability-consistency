# Pacote de replicação — Consistência de LLMs na avaliação de manutenibilidade de código

Versão 1.2 — revisão pós-auditoria; licenciamento dos materiais próprios aprovado. Este ZIP é uma cópia local preparada para revisão privada antes da publicação. O estudo empírico exploratório compara duas configurações modelo–CLI (GPT-6.2 Sol/Codex e Gemini 4 Carbon Low/Antigravity) na avaliação ordinal de modularidade, analisabilidade e modificabilidade. São 20 classes Python de cinco projetos, cinco repetições por configuração, 200 avaliações e 600 notas. O piloto separado contém três classes e 18 avaliações.

## Estrutura

- `docs/`: protocolo de busca, síntese e documentação da bibliografia, fichamentos, matriz e BibTeX (35 referências). Os PDFs de terceiros não são redistribuídos.
- `experimentos/dataset/`: 23 classes, candidatos, metadados, manifesto e licenças originais.
- `experimentos/docs/`: construção do dataset e protocolo experimental, incluindo histórico de revisões.
- `experimentos/config/`, `prompts/`, `scripts/`, `tests/`: instrumento final e testes locais.
- `experimentos/results/real/pilot/`: 18 avaliações, tabelas, gráficos, banco de dados e backup pré-normalização, todos os registros de coleta anonimizados.
- `experimentos/results/real/definitive/`: 200 avaliações, tabelas, gráficos e banco de dados anonimizados.
- `experimentos/results/real/isolation/`: 12 sondagens diagnósticas, incluindo falhas de configuração; separadas das avaliações.
- `definitivo_resultados_anonimizados.zip`: cópia compactada do diretório definitivo, para entrada do script independente.
- `consolidacao_etapa7/`: análise independente original, relatório, nove tabelas, cinco figuras em PNG/PDF, dependências e auditorias.
- `reanalise_pos_auditoria/`: novos scripts, ICs, direção, sensibilidade, lista de ferramentas e figuras revisadas.
- `docs/adendo_busca_pos_auditoria.md`, `experimentos/docs/adendo_pos_auditoria.md`: histórico de decisões, critérios e desvios.
- `PUBLICACAO.md`, `ANONIMIZACAO.md`, `LICENCAS.md`: orientações de disponibilização, anonimização e escopo das licenças.
- `LICENSES/`: textos integrais MIT e CC BY 4.0.
- `SHA256SUMS.txt`: hashes da versão preparada (não inclui o próprio manifesto).

## Reproduzir sem utilizar LLMs

Requer Python 3.11+ (recomenda-se 3.13 para as dependências fixadas), em ambiente virtual. Execute na raiz do pacote:

```bash
python -m venv .venv
```

Ative o ambiente (`.venv\\Scripts\\Activate.ps1` no PowerShell ou `source .venv/bin/activate` em Bash), então:

```bash
python -m pip install -r consolidacao_etapa7/requirements.txt
cd experimentos
python scripts/validate_dataset.py
python -m unittest discover -s tests
python scripts/run_experiment.py --split pilot
python scripts/run_experiment.py --split definitive
cd ..
python consolidacao_etapa7/reproduzir.py definitivo_resultados_anonimizados.zip experimentos/dataset/metadata.csv experimentos/dataset/manifest.json --out resultados_recalculados
python reanalise_pos_auditoria/reanalisar.py definitivo_resultados_anonimizados.zip --out resultados_recalculados/pos_auditoria
python reanalise_pos_auditoria/sensibilidade.py definitivo_resultados_anonimizados.zip experimentos/dataset/metadata.csv --out resultados_recalculados/pos_auditoria
```

Não use `python -O` (a auditoria utiliza assert). Os comandos de planejamento não fazem chamadas externas; a instalação das dependências pode exigir internet. Não execute com `--execute` para reproduzir a análise. O recálculo não modifica os dados publicados. `resultados_recalculados/` contém as tabelas e gráficos independentes.

Resultado esperado: 23 classes distintas, 15 testes aprovados, planejamento de 18/200 avaliações, fingerprint `1ad0ec43fbf594215914e547424164ab0c6881ef65febe1e8d446355a1492d63`. Auditoria definitiva: 200 registros válidos, 200 identificadores distintos de sessão, 12 respostas Markdown normalizadas, amplitude intramodelo máxima de 1 ponto. As nove tabelas CSV da análise original devem coincidir numericamente (tolerância de 1e-10). As análises posteriores estão em `reanalise_pos_auditoria/resultados/`. Consulte os adendos; não interpretar ICs exploratórios como evidência de superioridade.

## Repetir a coleta (opcional)

Use uma cópia separada do pacote, não os bancos publicados. As versões registradas são Codex CLI 0.172.0 e Antigravity CLI 1.5.23; disponibilidade dos modelos, autenticação e cotas dependem dos provedores. Consulte `experimentos/docs/protocolo_experimental.md`, desative integrações pessoais, mantenha o prompt e a configuração e valide o piloto antes da coleta definitiva. A repetição das chamadas não garante notas idênticas, pois o backend comercial não está fixado pelo fingerprint. Os dados desta versão não são simulados. Não publique logs de uma nova execução sem nova revisão de privacidade.

## Escopo e limites

As notas indicam julgamentos dos modelos, não qualidade verdadeira do código. A comparação é entre configurações modelo–CLI; ausência de eventos de ferramentas não demonstra isolamento absoluto. As correlações estruturais são exploratórias. O pacote não contém credenciais, conversas de apoio com IA, PDFs das publicações de terceiros ou logs de tentativas iniciais de API/CLI que não foram fornecidos para esta consolidação. Os originais não anonimizados devem permanecer em arquivo privado.

## Licenças

Consulte `LICENCAS.md`. Os termos de redistribuição dos códigos selecionados foram preservados. Os scripts e testes próprios são licenciados sob MIT, e a documentação, dados e visualizações próprios sob CC BY 4.0, na medida dos direitos dos autores. Registros dos provedores e conteúdo de terceiros não recebem automaticamente essas licenças. Conferir `LICENCAS.md` antes da publicação.
