# Pacote de consolidação — Etapa 7

- `relatorio_resultados.md`: relatório de referência para o artigo.
- `reproduzir.py`: auditoria e geração das tabelas e figuras, exclusivamente offline.
- `resultados/`: nove tabelas CSV, manifesto de auditoria JSON, cinco figuras PNG (300 dpi) e cinco PDF vetoriais.

## Reprodução

Python com as dependências de `requirements.txt`. Execute em um ambiente virtual:

```powershell
python -m pip install -r requirements.txt
python reproduzir.py "CAMINHO/definitivo_resultados.zip" "CAMINHO/metadata.csv" "CAMINHO/manifest.json" --out resultados_recalculados
```

Utilize os arquivos originais da coleta. Não execute Python com `-O`, pois as verificações de auditoria utilizam assert. O pacote não incorpora logs brutos nem dados de ambiente pessoal. Os hashes dos insumos usados estão em `resultados/audit.json`. Não altere o `run_experiment.py` ou a base original; este é um script separado para análise. As dependências foram registradas conforme o ambiente em que o recálculo foi executado.

Os arquivos CSV usam ponto decimal e vírgula como delimitador. As figuras PDF são vetoriais e as PNG têm resolução de 300 dpi. Todas as estatísticas são descritivas ou exploratórias, sem reivindicação de superioridade estatística ou acurácia.

## Versão pública sanitizada

Nesta versão, use `../definitivo_resultados_anonimizados.zip` como entrada, a partir desta pasta. `resultados/audit_original.json` conserva os hashes da análise original e `resultados/audit.json` registra os hashes da versão sanitizada. O recálculo das nove tabelas coincidiu com os resultados originais. Consulte `../ANONIMIZACAO.md`.
