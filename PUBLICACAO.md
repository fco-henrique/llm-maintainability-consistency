# Checklist para publicação dos artefatos

Plataforma escolhida: Anonymous GitHub para avaliação anônima.

## Antes de publicar

- [x] Aprovar as licenças dos artefatos próprios (MIT e CC BY 4.0).
- [ ] Verificar os termos dos provedores para redistribuição das respostas/logs e direitos de terceiros.
- [ ] Conferir a anonimização de documentos, logs, arquivos binários e metadados; não incluir conversas de apoio ou PDFs de terceiros.
- [ ] Confirmar que os arquivos de `experimentos/results/real/` são apenas as cópias sanitizadas desta versão.
- [ ] Conferir se a política do evento permite o serviço escolhido e se o acesso durará toda a avaliação.
- [ ] Preservar os dados originais em arquivo privado.

## Anonymous GitHub

1. Criar um repositório separado, de preferência privado, usando nome neutro (por exemplo `maintainability-llm-replication`). Não reutilizar o histórico do repositório pessoal do estudo.
2. Extrair o pacote e enviar somente os arquivos preparados, após a revisão dos direitos e da privacidade. Se usar Git, executar `git init`, `git add .` e, após conferir a pasta de resultados, `git add -f experimentos/results/real/` (a regra original ignora resultados reais para proteger novos logs). Conferir `git status` e `git diff --cached --stat` antes do commit e push. A configuração `.gitattributes` preserva os bytes do instrumento/dataset para evitar que conversões de fim de linha alterem o fingerprint.
3. Acessar https://anonymous.4open.science/, autenticar-se e selecionar/indicar o repositório. Conceder acesso somente ao repositório escolhido, se necessário e suportado na interface. Não tornar público o repositório identificado apenas para contornar limitações de acesso do serviço; se o serviço não suportar o privado, avaliar alternativa aceita pelo evento.
4. Configurar anonimização, prazo de validade suficiente e expiração sem redirecionar ao repositório original. Evitar termos genéricos que alterem nomes de bibliografia, código ou hashes. Não inserir no artigo o URL identificável do GitHub.
5. Abrir a URL anônima numa janela privada, sem autenticação. Verificar README, downloads dos arquivos e acesso a resultados, SQLite e ZIP. Baixar a cópia fornecida aos revisores e executar as verificações do README para garantir que a ferramenta não modificou os insumos.
6. Inserir a URL anônima no artigo, substituir a declaração provisória por descrição factual da disponibilidade e das licenças aprovadas. Recompilar e conferir paginação.

## Zenodo (alternativa ou versão permanente)

Acessar https://zenodo.org/ e criar depósito. Inserir título, descrição, metadados, arquivo ZIP aprovado e licenças. Publicar somente quando autorizado, pois a publicação gera DOI e metadados de autoria podem revelar a identidade. Para revisão anônima, verificar a modalidade de compartilhamento e testar o acesso antes de utilizar o link. Não presumir que um DOI reservado torna os arquivos acessíveis. Referências de apoio: https://help.zenodo.org/docs/get-started/quickstart/ e https://help.zenodo.org/docs/deposit/.

## Verificação final

- [ ] A URL funciona sem login para o público pretendido.
- [ ] Arquivos, tabelas, prompts, dataset, licenças e scripts estão acessíveis.
- [ ] Fingerprint e resultados podem ser reproduzidos a partir da cópia disponibilizada.
- [ ] Nenhum identificador de autoria indevido ou credencial é exibido.
- [ ] A declaração de disponibilidade contém URL real e termos efetivos de uso.

## Atualização pós-auditoria (v1.2)

Não reutilizar o diretório de desenvolvimento nem copiar `.git`. O ZIP revisado possui `consolidacao_etapa7/` e seus caminhos são os do README; não renomeá-lo para `consolidacao/` sem atualizar a documentação e regenerar hashes. Criar um novo repositório privado de nome neutro, não igual ao repositório pessoal, e publicar somente após revisão de direitos. Se preferir atualizar o repositório existente, confirmar que seu histórico, nome, metadados e a interface pública não revelam identidade; para revisão anônima estrita é mais seguro um novo repositório. O endereço informado anteriormente abre a interface, porém a listagem pública e o download não foram inspecionáveis automaticamente. Validar novo endereço em janela privada e baixar a cópia anônima, executar as instruções e conferir SHA256SUMS. Atualizar `secoes/09_disponibilidade_artefatos.tex` com o endereço verificado e remover a ressalva de atualização somente após publicação efetiva.
