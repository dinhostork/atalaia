# Backlog do Atalaia

Versão 1, 17/12/2026. Este arquivo é a origem das milestones, labels e issues do GitHub. Quando uma issue mudar no GitHub, o GitHub vale; este arquivo é revisto no fim de cada milestone.

## Como ler

- **Milestones** F0 a F5, cada uma com objetivo e portão de saída. Só se passa à próxima milestone com o portão cumprido.
- **Épicos** são as áreas do projeto; no GitHub viram labels `area:*`.
- **Histórias** no formato "Como <papel>, quero ..., para ...", com critérios de aceite em Dado/Quando/Então, pontos e milestone. Cada história vira uma issue.
- **Papéis**: fornecedor, candidato de concurso, jornalista, mantenedor, operador e rotulador.
- **Pontos** na escala 1, 2, 3, 5, 8. Um ponto é cerca de 1h15 de trabalho, contando PR, CI e documentação. A conta de fins de semana está no fim.

## Milestones

| Milestone | Objetivo | Portão de saída |
|---|---|---|
| **F0 Planejamento** | Decidir escopo, base legal, arquitetura e forma de coleta, com fonte citada. | ADRs 0001 a 0004 aceitas e horário de publicação medido. |
| **F1 Coleta e segmentação** | Ter cada edição e cada matéria guardadas de forma reproduzível, e saber no mesmo dia quando o site muda. | Um mês de edições coletadas, suplementos incluídos, conferido contra `ultimas_edicoes.json`, sem matéria faltando. |
| **F2 Gold set e linha de base** | Ter um conjunto rotulado e um classificador só de regras, com métricas reproduzíveis. | Primeiro relatório com a linha de base (`make eval`). |
| **F3 LLM, validação e custo** | Extrair campos com LLM, conferir tudo contra a fonte e medir o custo. É o coração do projeto. | O LLM supera a linha de base no conjunto de teste, com custo medido. |
| **F4 Alertas e entrega** | Entregar alertas diários a quem se inscreveu, por e-mail, Telegram e API. | Alertas diários em produção. |
| **F5 Publicação** | Contar os resultados: README com números, versão em inglês, demo e artigo. | README com resultados, README.en.md, demo e artigo publicados. |

O portão da F1 depende de calendário, não de esforço: a coleta precisa rodar um mês. Por isso a coleta diária começa assim que a US-15 estiver pronta, e a F2 anda em paralelo enquanto o mês corre.

## Épicos

| Épico | Label | O que cobre |
|---|---|---|
| Coleta | `area:coleta` | Descoberta de edições, árvore, matérias, cache, ritmo, teste de contrato e alarmes. |
| Segmentação | `area:segmentacao` | Normalização do texto, divisão de matérias com vários atos e deduplicação. |
| Avaliação | `area:avaliacao` | Gold set, rotulagem, métricas, `make eval` e avaliação em CI. |
| Extração | `area:extracao` | Classificação (regras e LLM), schemas, prompts e o adaptador do LLM. |
| Validação | `area:validacao` | As cinco checagens contra a fonte, mascaramento e fila de revisão. |
| Custo | `area:custo` | Registro de chamadas, tabela de preços, teto diário, filtro antes do LLM e relatórios de custo. |
| Entrega | `area:entrega` | Vigilâncias, e-mail, Telegram, webhook e API. |
| Docs | `area:docs` | ADRs, guias, README, artigo e pedido pela LAI. |
| Infra (proposto) | `area:infra` | Esqueleto Django, Docker Compose, CI e deploy. Não estava na lista de épicos; proponho separar para não misturar com coleta. |

## Labels

| Grupo | Labels | Uso |
|---|---|---|
| Tipo | `tipo:historia`, `tipo:bug`, `tipo:adr`, `tipo:tarefa` | Toda issue tem um. |
| Área | `area:coleta`, `area:segmentacao`, `area:avaliacao`, `area:extracao`, `area:validacao`, `area:custo`, `area:entrega`, `area:docs`, `area:infra` | Toda issue tem pelo menos um. |
| Fonte | `fonte:mudou` | Aberta pelo teste de contrato diário quando o DOOL muda. |
| Dados pessoais | `lgpd` | Toda issue que toca dado pessoal; pede leitura da ADR 0002. |
| Prioridade | `prioridade:alta`, `prioridade:media`, `prioridade:baixa` | Alta: bloqueia o portão da milestone. |
| Contribuição | `good first issue` | Tarefa pequena, bem delimitada, sem contexto escondido. |
| Decisão | `decisao-pendente` | Pergunta aberta de ADR esperando decisão do mantenedor. |

Proposta para os labels padrão do GitHub: apagar `bug`, `documentation`, `duplicate`, `enhancement`, `help wanted`, `invalid`, `question` e `wontfix` (cobertos pelos labels acima) e manter `good first issue`.

---

## F0 Planejamento

### US-01 Aceitar a ADR 0004 (coleta pelo HTML)

**Milestone** F0 · **Área** coleta · **Pontos** 1 · **Prioridade** alta · **Labels** `tipo:adr`, `area:coleta`, `prioridade:alta`, `decisao-pendente`

Como mantenedor, quero a forma de acesso ao DOOL decidida e documentada, para baixar as edições sem sobrecarregar o site.

- Dado a ADR 0004 com status "proposta", quando eu responder às perguntas abertas (onde roda o teste de contrato, termos de uso, histórico), então a ADR registra as respostas e muda para "aceita".
- Dado que alguma decisão mudou, quando a ADR for aceita, então o CHANGELOG registra a mudança.

### US-02 Medir o horário de publicação

**Milestone** F0 · **Área** coleta · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:tarefa`, `area:coleta`, `prioridade:alta`

Como operador, quero saber a que horas a edição do dia e os suplementos aparecem no DOOL, para agendar a coleta sem perguntar ao site à toa.

- Dado um script que consulta `edicoes_from_data.json` a cada 30 minutos, das 20h às 9h, com as regras de coleta, quando ele rodar por 10 edições seguidas, então docs/fonte/horario-publicacao.md traz, por edição, o primeiro horário em que ela apareceu, além da mediana e do máximo.
- Dado um dia com suplemento, quando o script rodar, então o horário do suplemento também é registrado.
- Dado o `Last-Modified` da árvore de cada edição, quando a tabela for montada, então ele aparece ao lado do horário medido.
- Dado o resultado, quando a medição terminar, então a ADR 0004 traz o horário da coleta principal.

### US-03 Aceitar a ADR 0001 (escopo do MVP)

**Milestone** F0 · **Área** docs · **Pontos** 1 · **Prioridade** alta · **Labels** `tipo:adr`, `area:docs`, `prioridade:alta`, `decisao-pendente`

Como mantenedor, quero o escopo do MVP escrito, para o projeto não crescer sem critério.

- Dado a ADR 0001 proposta, quando eu decidir sobre convocações e contratada MEI, então a ADR é aceita e as decisões aparecem no guia de rotulagem.

### US-04 Decidir a base legal e aceitar a ADR 0002

**Milestone** F0 · **Área** docs · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:adr`, `area:docs`, `lgpd`, `prioridade:alta`, `decisao-pendente`

Como mantenedor, quero as perguntas de LGPD respondidas por mim, com a lei conferida no Planalto, para que o projeto guarde só o necessário e diga isso em público.

- Dado a ADR 0002 com seis perguntas abertas, quando eu responder a cada uma, então a ADR registra a resposta e quem decidiu.
- Dado que o texto da lei foi lido na cópia da Câmara, quando a ADR for aceita, então os trechos citados foram conferidos no Planalto e a data da conferência está na seção Fontes.
- Dado o prazo de retenção decidido, quando a ADR for aceita, então ele aparece em config/limites.yaml como valor a implementar na F4.

### US-05 Aceitar a ADR 0003 (Celery com Redis)

**Milestone** F0 · **Área** docs · **Pontos** 1 · **Prioridade** media · **Labels** `tipo:adr`, `area:docs`, `prioridade:media`

Como mantenedor, quero a escolha da orquestração registrada com o volume medido, para reavaliar com critério quando o volume crescer.

- Dado a ADR 0003 proposta, quando eu a revisar, então ela é aceita ou volta com o motivo.

### US-06 Guia de rotulagem v1

**Milestone** F0 · **Área** avaliação · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como rotulador, quero exemplos de cada tipo e campo, com casos de fronteira, para rotular sempre do mesmo jeito.

- Dado os três tipos do MVP e o valor `outro`, quando eu abrir docs/rotulagem.md, então cada tipo tem definição, o que entra e o que não entra, e pelo menos dois exemplos reais com link para o DOOL.
- Dado cada campo (modalidade, número, objeto, valor, datas, CNPJ, vigência, vagas, etapa), quando eu rotular, então o guia diz como normalizar o valor (por exemplo, valor em reais com duas casas, datas ISO).
- Dado os casos de fronteira já vistos (matéria com dois atos, mesmo ato em duas matérias, termo aditivo na pasta "Resumo De Contrato", seleção simplificada), quando eu encontrar um deles, então o guia diz o que fazer.
- Dado a ADR 0002, quando eu rotular, então o guia diz quais campos nunca levam nome de pessoa.

### US-07 Enviar o pedido pela LAI e acompanhar

**Milestone** F0 · **Área** docs · **Pontos** 1 · **Prioridade** media · **Labels** `tipo:tarefa`, `area:docs`, `prioridade:media`

Como mantenedor, quero perguntar à EGBA por API, dados abertos, dump e termos de uso, para usar o canal oficial se ele existir.

- Dado o texto em docs/planning/pedido-lai.md, quando eu enviar pelo TAG, então a tabela de acompanhamento tem data e protocolo.
- Dado o prazo de 20 dias, quando ele vencer sem resposta, então a issue registra a reclamação (Decreto 24.375/2026, art. 28) ou o recurso.
- Dado a resposta, quando ela chegar, então ela vai para docs/fonte/ e a ADR 0004 é revista.

---

## F1 Coleta e segmentação

### US-10 Esqueleto do projeto

**Milestone** F1 · **Área** infra · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:infra`, `prioridade:alta`

Como mantenedor, quero o projeto Django com Docker Compose (PostgreSQL com pgvector, Redis, MinIO, worker e beat do Celery), para que qualquer pessoa suba o ambiente com um comando.

- Dado um clone limpo, quando eu rodar `docker compose up`, então web, worker, beat, PostgreSQL, Redis e MinIO sobem e o health check do Django responde.
- Dado o banco novo, quando as migrações rodarem, então a extensão pgvector está ativa.
- Dado um `.env.example`, quando eu copiar para `.env`, então nenhum segredo real está no repositório.

### US-11 CI e qualidade

**Milestone** F1 · **Área** infra · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:infra`, `prioridade:alta`

Como mantenedor, quero lint, tipos e testes em todo PR, para que a main só receba código verificado.

- Dado um PR, quando o CI rodar, então executa ruff, mypy e pytest com pytest-django, e falha se qualquer um falhar.
- Dado o repositório, quando eu fizer commit, então o pre-commit roda ruff e a checagem de formato.
- Dado o Dependabot configurado, quando houver atualização de dependência Python, Docker ou Actions, então ele abre PR.
- Dado a proteção da main, quando o CI falhar, então o merge fica bloqueado.

### US-12 Cliente HTTP educado

**Milestone** F1 · **Área** coleta · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:coleta`, `prioridade:alta`

Como operador, quero que toda requisição ao DOOL passe por um único cliente com ritmo, timeout, tentativas e User-Agent do projeto, para respeitar o site.

- Dado duas requisições seguidas, quando o cliente as fizer, então o intervalo entre elas é de pelo menos 5 segundos, mais até 2 segundos aleatórios.
- Dado um timeout ou erro 5xx, quando o cliente tentar de novo, então faz no máximo 3 tentativas, com espera de 30 s e 120 s.
- Dado uma resposta 403 ou 429, quando ela chegar, então a coleta para, registra o motivo e avisa o operador, sem nova tentativa.
- Dado o servidor com a cadeia TLS incompleta, quando o cliente conectar, então a verificação de certificado fica ligada e usa o intermediário versionado, conferido pela impressão digital da ADR 0004.

### US-13 Descobrir edições e suplementos

**Milestone** F1 · **Área** coleta · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:coleta`, `prioridade:alta`

Como operador, quero rodar `coletar --data AAAA-MM-DD` e descobrir todas as edições dessa data, suplementos incluídos, para não perder edição extra.

- Dado uma data com edição, quando eu rodar o comando, então cada item de `edicoes_from_data/<data>.json` vira uma edição com id, número, data, suplemento, nome do suplemento e páginas.
- Dado uma data sem edição, quando a resposta for `"erro": true`, então o comando registra "sem edição" e termina sem erro.
- Dado `ultimas_edicoes.json`, quando a conferência rodar, então lista as edições que o DOOL tem e o banco não tem.

### US-14 Árvore versionada

**Milestone** F1 · **Área** coleta · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:coleta`, `prioridade:alta`

Como operador, quero guardar cada versão da árvore de uma edição, para saber quando o DOOL regerou a árvore e o que mudou.

- Dado uma edição já coletada, quando eu pedir a árvore de novo, então a requisição é condicional (`If-None-Match` ou `If-Modified-Since`) e um 304 não grava nada.
- Dado uma árvore diferente da anterior, quando ela chegar, então vira nova versão com hash, e as matérias novas e removidas ficam registradas.
- Dado a árvore, quando ela for lida, então cada matéria guarda o caminho de pastas (caderno, seção, órgão, unidade, espécie), `data-materia-id`, `data-id`, `data-protocolo`, `pagina` e título.
- Dado o HTML real da árvore, com atributos sem espaço entre si (`pagina=""data-id=`, ADR 0004), quando ela for lida, então os três ids saem certos em todas as matérias.

### US-15 Matérias com cache, hash e armazenamento

**Milestone** F1 · **Área** coleta · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:coleta`, `prioridade:alta`

Como operador, quero rodar a coleta de uma data duas vezes sem baixar nada de novo nem duplicar registros, para reprocessar sem tocar no site.

- Dado uma matéria que não está no cache, quando a coleta rodar, então a resposta bruta (HTML ou PDF) vai para o MinIO com o SHA-256 dos bytes e a extensão tirada do `Content-Type`, e o banco guarda id, hash, `Content-Type` e caminho.
- Dado uma data já coletada, quando eu rodar a coleta de novo, então nenhuma requisição de matéria é feita e nenhum registro é duplicado.
- Dado `--forcar <materia-id>`, quando eu rodar, então só essa matéria é baixada de novo e, se o hash mudar, a versão anterior é mantida.
- Dado uma coleta interrompida, quando ela recomeçar, então continua da primeira matéria que falta.

### US-16 Testar o histórico e coletar para trás

**Milestone** F1 · **Área** coleta · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:coleta`, `prioridade:media`

Como rotulador, quero edições de meses diferentes, para o gold set não ficar preso ao último mês.

- Dado que a descoberta responde até 2015 e a árvore existe em 06/2025 mas não em 03/2015 (ADR 0004), quando eu procurar com as regras de coleta, então a ADR 0004 registra a partir de quando `/html/<id>.html` existe.
- Dado que o histórico responde, quando eu rodar `coletar --de --ate`, então as edições do intervalo são coletadas no mesmo ritmo, no máximo uma edição por execução agendada.

### US-17 Normalização do texto da matéria

**Milestone** F1 · **Área** segmentação · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:segmentacao`, `prioridade:alta`

Como mantenedor, quero o texto limpo de cada matéria, com o mapa de posições para o HTML bruto, para que extração e validação trabalhem sobre o mesmo texto.

- Dado o HTML exportado do Word, quando for normalizado, então estilos e marcação somem, os parágrafos ficam e as quebras no meio de frase viram espaço.
- Dado hifenização no fim de linha e datas com espaços ("16 / 12 / 2026"), quando normalizar, então viram "16/12/2026" e a palavra inteira.
- Dado um offset no texto normalizado, quando eu pedir a posição original, então recebo o trecho correspondente do texto extraído do HTML.
- Dado uma matéria em PDF (como a 1152443, ADR 0004), quando for normalizada, então o texto sai da camada de texto do PDF, com o mesmo mapa de posições; sem camada de texto, a matéria fica marcada como não normalizada.
- Dado as fixtures de matérias salvas, quando os testes rodarem, então o texto normalizado bate com o esperado.

### US-18 Matérias com mais de um ato

**Milestone** F1 · **Área** segmentação · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:segmentacao`, `prioridade:media`

Como mantenedor, quero dividir uma matéria que traz vários atos, para que cada ato gere no máximo um alerta.

- Dado uma matéria com um ato, quando a segmentação rodar, então ela vira um ato com o texto inteiro.
- Dado a matéria 1374806 (editais 201/2026 e 202/2026), quando a segmentação rodar, então ela vira dois atos com os offsets certos.
- Dado uma matéria em que o divisor não tem certeza, quando a segmentação rodar, então a matéria fica inteira e marcada para revisão.

### US-19 Deduplicação

**Milestone** F1 · **Área** segmentação · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:segmentacao`, `prioridade:media`, `good first issue`

Como fornecedor, quero receber um aviso só uma vez, mesmo quando o DOE publica o mesmo ato em duas matérias, para não ter ruído na caixa de entrada.

- Dado duas matérias com o mesmo texto normalizado (como os protocolos 1265258 e 1265259 de 17/12/2026), quando a deduplicação rodar, então uma é a principal e a outra aponta para ela.
- Dado duas matérias diferentes, quando a deduplicação rodar, então nenhuma é marcada.

### US-20 Teste de contrato

**Milestone** F1 · **Área** coleta · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:coleta`, `fonte:mudou`, `prioridade:alta`

Como mantenedor, quero saber no mesmo dia quando a estrutura do DOOL mudar, para corrigir o coletor antes de perder edições.

- Dado fixtures salvas (os três JSON, uma árvore e matérias escolhidas sem dados pessoais), quando um PR rodar no CI, então os parsers são testados sem rede.
- Dado a verificação diária com rede, rodando na VPS como tarefa do Celery beat (ADR 0004), quando ela baixar a descoberta e a árvore do dia, então confere chaves do JSON, `ul#tree`, `a.linkMateria` com os três ids, a hierarquia de pastas e o `Content-Type` das matérias (HTML ou PDF).
- Dado uma diferença de estrutura, quando a verificação terminar, então abre uma issue com o label `fonte:mudou` e o diff pela API do GitHub, com um token fine-grained limitado ao repositório e à permissão Issues, sem duplicar se já houver uma aberta.
- Dado o intermediário TLS versionado, quando o servidor passar a enviar a cadeia certa, então a verificação avisa que o arquivo pode sair.

### US-21 Alarme de edição vazia ou fora do normal

**Milestone** F1 · **Área** coleta · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:coleta`, `prioridade:alta`

Como operador, quero ser avisado quando uma edição vier vazia ou muito menor que o normal, para saber da falha silenciosa no mesmo dia.

- Dado uma edição normal com zero matérias, quando a coleta terminar, então o alarme dispara.
- Dado uma edição normal com menos da metade da mediana das últimas 10 edições normais, quando a coleta terminar, então o alarme dispara.
- Dado um suplemento com 2 matérias, quando a coleta terminar, então o alarme não dispara (suplementos têm regra própria).

### US-22 Agenda de coleta e reconferência

**Milestone** F1 · **Área** coleta · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:coleta`, `prioridade:media`

Como operador, quero a coleta agendada com reconferências, para pegar suplementos da noite e árvores regeradas.

- Dado o horário medido na US-02, quando o Celery beat rodar, então a coleta principal começa depois dele.
- Dado a tarde e as 22h30, quando o beat rodar, então a árvore do dia é conferida com requisição condicional.
- Dado o dia seguinte, quando o beat rodar, então a data anterior é conferida de novo.

---

## F2 Gold set e linha de base

### US-30 Formato do gold set

**Milestone** F2 · **Área** avaliação · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `lgpd`, `prioridade:alta`

Como rotulador, quero um formato JSONL validado, para que os rótulos guardem offsets e links sem copiar nomes.

- Dado uma linha do gold set, quando o validador rodar, então ela tem `edicao_id`, `materia_id`, hash do texto normalizado, offsets, tipo, campos esperados e divisão (`dev` ou `test`).
- Dado uma linha com o texto da matéria ou um campo com padrão de CPF, quando o validador rodar, então ela é rejeitada.
- Dado o hash, quando a matéria baixada tiver outro texto, então o validador avisa que o rótulo precisa ser revisto.

### US-31 Ferramenta de rotulagem

**Milestone** F2 · **Área** avaliação · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como rotulador, quero ver a matéria normalizada, marcar o ato e preencher os campos numa tela só, para rotular rápido e sem erro de offset.

- Dado uma matéria da amostra, quando eu abrir no Django admin, então vejo o texto, o caminho na árvore e o link do DOOL.
- Dado um trecho selecionado, quando eu salvar, então os offsets são gravados a partir do texto normalizado.
- Dado o fim da sessão, quando eu exportar, então sai o JSONL que passa no validador da US-30.

### US-32 Amostragem e divisão dev/test

**Milestone** F2 · **Área** avaliação · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como mantenedor, quero sortear as edições com semente fixa e dividir dev e test uma vez só, para que o número do README não seja ajustado no conjunto de teste.

- Dado as edições coletadas, quando eu rodar a amostragem com semente, então saem edições de meses diferentes, com dias cheios e fracos, e o resultado é sempre o mesmo.
- Dado a divisão feita, quando alguém tentar mover uma matéria de test para dev, então um teste falha.

### US-33 Primeiro lote rotulado

**Milestone** F2 · **Área** avaliação · **Pontos** 8 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como rotulador, quero algumas dezenas de atos por tipo do MVP rotulados, para medir acerto com algum significado.

- Dado a amostra, quando o lote terminar, então há pelo menos 40 atos de cada tipo (licitação, contrato, concurso) e 100 atos `outro`, divididos entre dev e test.
- Dado o lote, quando o validador rodar, então todas as linhas passam.
- Dado um caso que o guia não cobre, quando eu encontrar, então o guia ganha o caso no mesmo PR.

### US-34 Segunda rotulagem e concordância

**Milestone** F2 · **Área** avaliação · **Pontos** 2 · **Prioridade** baixa · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:baixa`

Como rotulador, quero rotular de novo uma amostra dias depois, para saber quanto concordo comigo mesmo.

- Dado 30 atos sorteados do lote, quando eu rotular de novo sem ver o rótulo anterior, então o relatório mostra a concordância de tipo (kappa) e de cada campo.

### US-35 Classificador só de regras

**Milestone** F2 · **Área** extração · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:extracao`, `prioridade:alta`

Como mantenedor, quero um classificador por pasta da árvore, cabeçalho e palavras-chave, para ter a linha de base que todo resultado com LLM precisa superar.

- Dado um ato, quando o classificador rodar, então devolve um tipo do enum (ou `outro`) e a regra que decidiu.
- Dado o conjunto dev, quando eu ajustar regras, então o conjunto test não é usado.
- Dado o conjunto test, quando `make eval` rodar, então precisão, revocação e F1 por tipo aparecem no relatório.

### US-36 Extrator de campos por regras

**Milestone** F2 · **Área** extração · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:extracao`, `prioridade:media`

Como mantenedor, quero extrair por regex os campos fáceis (número do ato, CNPJ, valor e datas), para comparar o acerto por campo do LLM com uma linha de base.

- Dado um ato rotulado, quando o extrator rodar, então devolve os campos que encontrou, com valores em Decimal e datas ISO.
- Dado o conjunto test, quando `make eval` rodar, então o acerto exato e normalizado por campo aparece no relatório.

### US-37 `make eval`

**Milestone** F2 · **Área** avaliação · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como mantenedor, quero um comando que roda a avaliação e gera relatorio.json e um resumo em Markdown, para reproduzir qualquer número do README.

- Dado o gold set e uma estratégia, quando eu rodar `make eval ESTRATEGIA=regras`, então sai relatorio.json com métricas por tipo, matriz de confusão e acerto por campo, e um resumo.md.
- Dado o mesmo commit e o mesmo gold set, quando eu rodar duas vezes, então os números são iguais.
- Dado o relatório, quando eu abrir o resumo, então ele diz commit, data, estratégia e tamanho de cada divisão.

### US-38 Avaliação pequena em todo PR

**Milestone** F2 · **Área** avaliação · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:media`

Como mantenedor, quero a avaliação da linha de base rodando no CI, para que uma regressão de parsing ou de métrica quebre o PR.

- Dado um PR, quando o CI rodar, então `make eval` roda num subconjunto fixo do dev, sem rede e sem chave de API.
- Dado uma queda de F1 em relação à main, quando o CI terminar, então o resumo aparece no PR.

---

## F3 LLM, validação e custo

### US-40 Adaptador do LLM e registro de chamadas

**Milestone** F3 · **Área** extração · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:extracao`, `area:custo`, `prioridade:alta`

Como mantenedor, quero um adaptador fino em extracao/llm.py com provedor e modelo vindos de configuração, para comparar modelos sem mexer no pipeline.

- Dado a configuração com provedor e modelo, quando a extração rodar, então o adaptador chama o provedor certo e devolve a saída estruturada.
- Dado cada chamada, quando ela terminar, então a tabela `llm_call` guarda modelo, versão do prompt, tokens de entrada, saída e cache, latência, tentativas, ato e edição.
- Dado um erro do provedor, quando ele acontecer, então a chamada é registrada com o erro e não derruba a edição inteira.

### US-41 Schemas Pydantic dos alertas

**Milestone** F3 · **Área** extração · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:extracao`, `prioridade:alta`

Como mantenedor, quero um modelo Pydantic por tipo, com parte comum e enums fechados, para que a saída do LLM tenha forma conhecida.

- Dado a parte comum (id, tipo, edição, órgão, ato, trecho_fonte, resumo, proveniência), quando um alerta for criado, então todos os campos obrigatórios existem.
- Dado um valor monetário, quando o modelo validar, então ele é Decimal com duas casas; float é recusado.
- Dado um valor de enum fora da lista, quando o modelo validar, então a validação falha com mensagem clara.

### US-42 Prompts versionados e extração por tipo

**Milestone** F3 · **Área** extração · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:extracao`, `prioridade:alta`

Como fornecedor, quero os campos de cada licitação e contrato extraídos com o órgão, o objeto e o valor, para decidir em segundos se o ato me interessa.

- Dado um ato candidato, quando a extração rodar, então o prompt do tipo (com versão) pede saída estruturada no schema da US-41.
- Dado uma saída inválida, quando a validação de schema falhar, então há uma nova tentativa com o erro no prompt; na segunda falha, o ato vai para revisão.
- Dado uma mudança de prompt, quando ela for feita, então a versão muda e a avaliação compara as versões.

### US-43 Filtro por embeddings antes do LLM

**Milestone** F3 · **Área** custo · **Pontos** 5 · **Prioridade** media · **Labels** `tipo:historia`, `area:custo`, `area:extracao`, `prioridade:media`

Como mantenedor, quero um filtro barato (regras mais similaridade no pgvector) antes do LLM, para mandar ao modelo só os atos com chance de ser do MVP.

- Dado os atos de uma edição, quando o filtro rodar, então cada ato recebe uma pontuação e só os acima do limiar vão ao LLM.
- Dado o conjunto dev, quando o limiar for escolhido, então a revocação do filtro para os tipos do MVP fica acima do valor definido em eval/limites.yaml.
- Dado o relatório, quando `make eval` rodar, então aparece quantos atos o filtro cortou e quanto isso economizou.

### US-44 Checagens de schema e trecho literal

**Milestone** F3 · **Área** validação · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:validacao`, `prioridade:alta`

Como fornecedor, quero que todo alerta mostre um trecho que existe de fato no ato, para confiar que o campo não foi inventado.

- Dado uma saída que não valida no schema do tipo, quando a validação rodar, então o alerta não sai e a checagem `schema` conta uma falha.
- Dado um `trecho_fonte` que não aparece no texto do ato depois de normalizar espaços e hifenização, quando a validação rodar, então o alerta não sai e a checagem `trecho` conta uma falha.

### US-45 Campos dentro do trecho e formatos

**Milestone** F3 · **Área** validação · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:validacao`, `prioridade:alta`

Como fornecedor, quero que número, CNPJ, valor e datas sejam conferidos no texto e no formato, para não receber um valor errado com cara de oficial.

- Dado um campo extraído (número do ato, CNPJ, valor, data), quando ele não aparecer no texto do ato normalizado, então o alerta não sai.
- Dado um CNPJ com dígito verificador errado, quando a validação rodar, então o alerta não sai.
- Dado uma data posterior à data da edição (fora as datas futuras esperadas, como abertura da licitação e fim da vigência), quando a validação rodar, então o alerta não sai.

### US-46 Coerência com cabeçalho e órgãos

**Milestone** F3 · **Área** validação · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:validacao`, `prioridade:media`

Como mantenedor, quero que número e data do ato batam com o cabeçalho e que o órgão esteja na lista conhecida, para pegar troca de ato ou de órgão.

- Dado o cabeçalho reconhecido pela segmentação, quando número ou data extraídos forem diferentes, então o alerta não sai.
- Dado a lista de órgãos montada a partir das pastas da árvore, quando o órgão extraído não estiver nela, então o alerta não sai e o órgão vai para revisão.

### US-47 Fila de revisão

**Milestone** F3 · **Área** validação · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:validacao`, `prioridade:media`

Como operador, quero ver no Django admin os atos reprovados, com a checagem que falhou, para corrigir prompts e regras.

- Dado um ato reprovado, quando eu abrir a fila, então vejo o texto, a saída do LLM, as checagens e o link do DOOL.
- Dado um ato revisado, quando eu aprovar ou descartar, então a decisão fica registrada.

### US-48 Tabela de preços e custo em Decimal

**Milestone** F3 · **Área** custo · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:custo`, `prioridade:alta`, `good first issue`

Como mantenedor, quero o custo de cada chamada calculado dos tokens devolvidos pela API e de uma tabela de preços versionada, para que nenhum número de custo seja estimado à mão.

- Dado config/precos.yaml, quando um preço for adicionado, então ele tem modelo, preço por milhão de tokens de entrada, saída e cache, data e link da página oficial do provedor.
- Dado uma chamada registrada, quando o custo for calculado, então ele é Decimal e usa o preço vigente na data da chamada.
- Dado um modelo sem preço na tabela, quando a extração rodar, então ela para com erro claro.

### US-49 Teto diário de gasto

**Milestone** F3 · **Área** custo · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:custo`, `prioridade:alta`

Como operador, quero que a extração pare quando o gasto do dia passar do teto, para não ter conta alta num dia cheio.

- Dado o teto em config/limites.yaml, quando o custo acumulado do dia passar dele, então a fila de extração pausa e o operador é avisado.
- Dado o dia seguinte ou um aumento manual do teto, quando a extração retomar, então continua dos atos pendentes.

### US-50 Cassetes do LLM

**Milestone** F3 · **Área** avaliação · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como mantenedor, quero as respostas do LLM gravadas para o subconjunto do CI, para avaliar em todo PR sem chave de API e sem custo.

- Dado o subconjunto fixo do dev, quando eu gravar cassetes com o modelo real, então cada resposta é guardada com o hash do prompt.
- Dado um PR sem chave de API, quando o CI rodar a avaliação com LLM, então usa os cassetes e falha se um prompt não tiver cassete.

### US-51 Avaliação completa com o modelo real

**Milestone** F3 · **Área** avaliação · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:avaliacao`, `prioridade:alta`

Como mantenedor, quero a avaliação completa no conjunto de teste, manual ou semanal, para ter o número que vai ao README.

- Dado o workflow manual ou agendado, quando ele rodar com a chave de API, então gera relatorio.json e resumo.md como artefatos.
- Dado eval/limites.yaml, fixado depois da primeira linha de base, quando o F1 de algum tipo cair mais que o limite, então o workflow falha.

### US-52 Comparação de estratégias

**Milestone** F3 · **Área** custo · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:custo`, `area:avaliacao`, `prioridade:media`

Como jornalista, quero ver lado a lado o acerto e o custo de cada estratégia, para saber quanto o modelo acrescenta e a que preço.

- Dado as estratégias "só regras", "filtro e modelo pequeno" e "filtro e modelo maior", quando a avaliação completa rodar, então a tabela cruza F1 por tipo, taxa de trecho não encontrado e custo.
- Dado a tabela, quando ela for publicada, então traz commit, data, modelos e versão dos prompts.

### US-53 Custo por edição e por alerta

**Milestone** F3 · **Área** custo · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:custo`, `prioridade:media`

Como jornalista, quero o custo por edição (mediana e p95) e por alerta entregue, para comparar o Atalaia com outras ferramentas.

- Dado as chamadas de um período, quando o relatório de custo rodar, então mostra mediana e p95 do custo por edição e o custo por alerta que passou na validação, em Decimal.

### US-54 Mascaramento de CPF e matrícula

**Milestone** F3 · **Área** validação · **Pontos** 2 · **Prioridade** alta · **Labels** `tipo:historia`, `area:validacao`, `lgpd`, `prioridade:alta`

Como mantenedor, quero mascarar CPF e matrícula antes de enviar ao LLM e antes de mostrar um trecho, para seguir a ADR 0002.

- Dado um texto com CPF em formatos variados (com e sem pontuação), quando o mascaramento rodar, então todos ficam no formato `***.456.789-**`.
- Dado um alerta pronto, quando um campo de saída casar com padrão de CPF, então um teste falha.
- Dado a checagem de trecho literal, quando ela rodar, então usa o texto original, não o mascarado.

---

## F4 Alertas e entrega

### US-60 Vigilâncias por tipo, órgão e termo

**Milestone** F4 · **Área** entrega · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:entrega`, `prioridade:alta`

Como fornecedor, quero cadastrar uma vigilância por tipo, órgão e palavras do objeto, para receber só as licitações e contratos do meu ramo.

- Dado uma vigilância "licitação, SEFAZ, manutenção predial", quando um alerta validado casar com ela, então o alerta entra na fila de entrega dessa vigilância.
- Dado um termo com padrão de CPF ou nome de pessoa na vigilância, quando eu tentar salvar, então ela é recusada (ADR 0002).

### US-61 Alerta por e-mail

**Milestone** F4 · **Área** entrega · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:entrega`, `prioridade:alta`

Como fornecedor, quero um e-mail por dia com os alertas das minhas vigilâncias, para acompanhar sem abrir o DOE.

- Dado alertas do dia, quando o envio rodar, então mando um e-mail com os campos, o trecho e o link do DOOL de cada alerta.
- Dado qualquer e-mail, quando ele for montado, então traz o aviso de que não substitui a publicação oficial e o link de descadastro.

### US-62 Alerta por Telegram

**Milestone** F4 · **Área** entrega · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:entrega`, `prioridade:media`

Como candidato de concurso, quero receber no Telegram o aviso de edital, prorrogação ou resultado do órgão que acompanho, para não perder prazo.

- Dado uma vigilância de concurso ligada a um chat, quando sair um alerta, então recebo uma mensagem com órgão, cargo, vagas, prazo, etapa e link.
- Dado o comando de parar, quando eu enviar, então a vigilância é desligada e o id do chat apagado.

### US-63 API de alertas

**Milestone** F4 · **Área** entrega · **Pontos** 5 · **Prioridade** media · **Labels** `tipo:historia`, `area:entrega`, `prioridade:media`

Como jornalista, quero consultar e exportar os alertas por API, para cruzar com outras bases.

- Dado a API DRF, quando eu pedir alertas por tipo, órgão e intervalo de datas, então recebo JSON paginado no schema público.
- Dado a API, quando eu tentar buscar por texto livre ou nome, então não existe esse filtro.
- Dado uma chave de API, quando eu passar do limite de requisições, então recebo 429.

### US-64 Webhook

**Milestone** F4 · **Área** entrega · **Pontos** 2 · **Prioridade** baixa · **Labels** `tipo:historia`, `area:entrega`, `prioridade:baixa`

Como jornalista, quero que os alertas da minha vigilância cheguem a um webhook, para alimentar uma planilha ou um robô da redação.

- Dado um webhook cadastrado, quando sair um alerta, então ele recebe um POST assinado com o JSON do alerta e há novas tentativas se falhar.

### US-65 Consulta sobre os alertas e custo por consulta

**Milestone** F4 · **Área** custo · **Pontos** 5 · **Prioridade** media · **Labels** `tipo:historia`, `area:custo`, `area:entrega`, `prioridade:media`

Como jornalista, quero fazer uma pergunta sobre os alertas já extraídos ("licitações de TI da SEFAZ na última semana"), para não montar filtros à mão.

- Dado uma pergunta, quando ela for respondida, então a resposta usa só alertas já extraídos e cita cada alerta com o link do DOOL.
- Dado cada consulta, quando ela terminar, então o custo dela fica registrado e o README publica o custo por consulta (mediana e p95).

### US-66 Deploy na VPS

**Milestone** F4 · **Área** infra · **Pontos** 5 · **Prioridade** alta · **Labels** `tipo:historia`, `area:infra`, `prioridade:alta`

Como operador, quero o Atalaia rodando na VPS no Brasil, com backup e monitoramento mínimo, para entregar alertas todo dia sem minha máquina ligada.

- Dado a VPS, quando eu fizer o deploy pelo Docker Compose de produção, então todos os serviços sobem com segredos fora do repositório.
- Dado o banco e o MinIO, quando o backup diário rodar, então há cópia restaurável, testada uma vez.
- Dado uma falha de coleta ou entrega, quando ela acontecer, então recebo aviso.

### US-67 Retenção e exclusão de conta

**Milestone** F4 · **Área** entrega · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:entrega`, `lgpd`, `prioridade:alta`

Como operador, quero apagar o que passou do prazo de retenção e excluir contas a pedido, para cumprir a ADR 0002.

- Dado o prazo em config/limites.yaml, quando a tarefa de retenção rodar, então HTML bruto, textos e alertas mais velhos que o prazo são apagados, menos as matérias citadas pelo gold set.
- Dado um pedido de exclusão, quando eu confirmar, então e-mail, id do Telegram, vigilâncias e chaves de API da pessoa são apagados.

---

## F5 Publicação

### US-80 README com resultados

**Milestone** F5 · **Área** docs · **Pontos** 3 · **Prioridade** alta · **Labels** `tipo:historia`, `area:docs`, `prioridade:alta`

Como jornalista, quero ver no README quanto o Atalaia acerta e quanto custa, para decidir se confio nele.

- Dado a última avaliação completa, quando o README for atualizado, então traz a tabela por tipo (precisão, revocação, F1, custo por alerta), a taxa de trecho não encontrado, o custo mediano por edição e o custo por consulta, com commit e data.
- Dado o README, quando alguém ler, então ele diz o que "consulta" significa e que os alertas não substituem o DOE.

### US-81 README.en.md

**Milestone** F5 · **Área** docs · **Pontos** 2 · **Prioridade** media · **Labels** `tipo:historia`, `area:docs`, `prioridade:media`, `good first issue`

Como mantenedor, quero o README em inglês, para alcançar quem não lê português.

- Dado o README.md, quando o README.en.md for escrito, então tem as mesmas seções e números, e cada um aponta para o outro.

### US-82 Demo

**Milestone** F5 · **Área** docs · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:docs`, `prioridade:media`

Como jornalista, quero ver o Atalaia funcionando antes de instalar, para entender o que ele entrega.

- Dado uma edição real, quando a demo for gravada, então mostra coleta, alerta validado com trecho e link, e o relatório de avaliação, sem dados pessoais na tela.

### US-83 Artigo técnico

**Milestone** F5 · **Área** docs · **Pontos** 5 · **Prioridade** media · **Labels** `tipo:historia`, `area:docs`, `prioridade:media`

Como mantenedor, quero um artigo que conte as decisões e os números, para mostrar o método a quem avalia o projeto.

- Dado os relatórios da F3, quando o artigo for publicado, então explica coleta, validação contra a fonte, avaliação e custo, com links para as ADRs e os relatórios.

### US-84 Documentação de arquitetura e avaliação

**Milestone** F5 · **Área** docs · **Pontos** 3 · **Prioridade** media · **Labels** `tipo:historia`, `area:docs`, `prioridade:media`

Como mantenedor, quero docs/arquitetura.md e docs/avaliacao.md atualizados, para que uma pessoa nova entenda o pipeline e a metodologia sem ler o código.

- Dado o pipeline das sete etapas, quando docs/arquitetura.md for escrito, então tem o diagrama e o papel de cada tabela.
- Dado as métricas, quando docs/avaliacao.md for escrito, então define cada métrica, as divisões e como reproduzir.

### US-85 Versão 1.0

**Milestone** F5 · **Área** docs · **Pontos** 1 · **Prioridade** media · **Labels** `tipo:tarefa`, `area:docs`, `prioridade:media`

Como mantenedor, quero publicar a versão 1.0 com changelog, para marcar o fim do MVP.

- Dado o CHANGELOG, quando a release for criada, então as notas listam o que entrou desde a última versão e os resultados da avaliação.

---

## Estimativa em fins de semana

Hipótese de velocidade: um fim de semana de 8 a 10 horas rende de 6 a 8 pontos. É uma hipótese: depois de três fins de semana, a velocidade medida substitui esta.

| Milestone | Pontos | Fins de semana (6 a 8 pontos cada) |
|---|---|---|
| F0 Planejamento | 14 | 2 (a medição do horário corre em paralelo, em dias de semana) |
| F1 Coleta e segmentação | 42 | 5 a 7, mais o mês de coleta do portão, em paralelo com a F2 |
| F2 Gold set e linha de base | 34 | 4 a 6 |
| F3 LLM, validação e custo | 46 | 6 a 8 |
| **F0 a F3** | **136** | **17 a 23** |
| F4 Alertas e entrega | 31 | 4 a 5 |
| F5 Publicação | 17 | 2 a 3 |

F0 a F3 passam de 10 fins de semana com folga. Esta sessão já adiantou boa parte da F0 (backlog, rascunhos das ADRs e do pedido), mas o grosso está na F1 a F3.

### O que cortar se F0 a F3 passarem de 10 fins de semana

Em ordem: primeiro o que menos afeta o portão da F3 (LLM supera a linha de base, com custo medido).

| # | Corte | Economia |
|---|---|---|
| 1 | Filtro por embeddings (US-43) sai; o filtro fica só por pasta da árvore e regras. A tabela do README compara "só regras" com "regras e modelo". | 5 |
| 2 | Extrator de campos por regras (US-36) sai; a linha de base fica só na classificação, e o acerto por campo compara modelos entre si. | 3 |
| 3 | Segunda rotulagem (US-34) vai para a F5. | 2 |
| 4 | Ferramenta de rotulagem (US-31) vira um script de terminal que grava o JSONL, sem tela no admin. | 3 |
| 5 | Primeiro lote (US-33) com 25 atos por tipo e 60 `outro`, crescendo na F4. | 3 |
| 6 | Matérias com vários atos (US-18): só detectar e marcar; a matéria vai inteira ao LLM. | 2 |
| 7 | Teste de contrato (US-20): só a verificação diária de estrutura e contagem, com o alarme da US-21 junto. | 4 |
| 8 | Fila de revisão (US-47): só um status e um filtro no admin padrão. | 1 |
| 9 | Comparação (US-52) com duas estratégias; o modelo maior só se sobrar tempo. | 1 |
| 10 | Reconferência (US-22): só a coleta da manhã e a conferência do dia seguinte. | 1 |
| 11 | Concurso sai da F2 e F3 e entra na F4, com o portão da F3 valendo para licitação e contrato. Contraria a ADR 0001; só se os cortes anteriores não bastarem. | 6 |

Com os cortes 1 a 10, F0 a F3 caem para 111 pontos (14 a 19 fins de semana); com o 11, para 105 (13 a 18). Mesmo com todos os cortes, caber em 10 fins de semana pede uma velocidade de 10 a 11 pontos por fim de semana. A recomendação é medir a velocidade nos três primeiros fins de semana da F1 e, se ela ficar abaixo de 8, aplicar os cortes 1 a 10 de uma vez e decidir o 11 no início da F2.
