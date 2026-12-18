---
status: proposta
data: 2026-12-17
decisores: mantenedor
---

# 0003. Celery com Redis em vez de Kafka

## Contexto e problema

O pipeline tem sete etapas (coleta, texto, segmentação, filtro, extração, validação, entrega). Elas precisam rodar em horário marcado, em ordem, com novas tentativas, e poder recomeçar de qualquer ponto. A coleta tem uma exigência a mais: uma requisição por vez ao DOOL, em todo o sistema (ADR 0004).

É preciso escolher como agendar e encadear essas etapas.

## O volume medido

- Uma edição normal por dia útil, de terça a sábado, com falhas: 21 edições normais e 6 suplementos entre 17/11 e 17/12/2026.
- A edição de 17/12/2026 tinha 783 matérias; o suplemento de 16/12/2026, 2.
- Com o ritmo da ADR 0004 (pausa mínima de 5 s), coletar uma edição grande leva cerca de 80 minutos.
- Ao LLM vai só uma fração: a edição de 17/12/2026 tinha 194 matérias no caderno Licitações, mais os concursos do Executivo.

São alguns milhares de tarefas por dia, no máximo.

## Fatores de decisão

- Operação por uma pessoa, numa VPS.
- Agendamento (coleta de manhã, conferências à tarde e à noite).
- Uma fila de coleta com um único consumidor, para garantir uma requisição por vez.
- Novas tentativas com espera crescente.
- Reprocessar uma edição a partir de qualquer etapa.
- Stack que o mantenedor já domina (Django).

## Opções consideradas

1. **Celery com Redis** (broker), Celery beat para o agendamento.
2. **Kafka**, com consumidores por etapa.
3. **Cron chamando comandos do Django** (`manage.py coletar`), sem fila.
4. Outra fila em Python (RQ, Dramatiq).

## Decisão

Opção 1, **Celery com Redis**.

- **Filas separadas por etapa.** A fila `coleta` tem um worker com concorrência 1; as demais podem ter mais. A pausa entre requisições fica no cliente HTTP da coleta, não no Celery, para valer também nos comandos manuais.
- **O estado fica no PostgreSQL, não na fila.** Cada etapa grava o resultado numa tabela própria (edição, matéria, texto, ato, classificação, extração, validação, alerta), com status. Reprocessar é enfileirar de novo a partir das linhas do banco. A fila só transporta ids.
- **Celery beat** agenda a coleta e as conferências.
- **Tarefas idempotentes.** Rodar a mesma tarefa duas vezes não duplica nada (chaves únicas por `materia_id` e hash).

### Por que não Kafka

Kafka resolve volume alto, retenção longa do log de eventos, vários consumidores independentes lendo o mesmo fluxo e reprocessamento pelo log. O Atalaia não tem nenhum desses problemas: o volume é de milhares de mensagens por dia, o reprocessamento vem do PostgreSQL e há um consumidor por etapa. Kafka acrescentaria um cluster (ou um serviço gerenciado) para operar sozinho, sem ganho mensurável.

### Por que não só cron

Cron com comandos resolveria a F1. Ficaria curto na F3 e na F4: novas tentativas com espera, paralelismo da extração, fila de entrega de alertas e o teto diário de gasto. O Celery entra desde o começo para não reescrever a orquestração depois.

## Consequências

**Positivas**

- Uma peça a menos para operar (o Redis já serve de cache).
- A garantia de uma requisição por vez é simples: um worker, concorrência 1.
- Reprocessar é uma consulta ao banco mais um enfileiramento.

**Negativas**

- O Redis como broker não é durável como o Kafka; uma mensagem perdida precisa ser recuperada pelo status no banco (uma tarefa periódica procura linhas paradas).
- O Celery tem configuração própria para aprender e testar (`acks_late`, tempo de visibilidade, rotas de filas); os detalhes serão conferidos na documentação do Celery na implementação.

## Quando reavaliar

- Mais de uma fonte grande (por exemplo, diários municipais pelo Querido Diário) e dezenas de milhares de documentos por dia.
- Vários consumidores independentes do mesmo fluxo de atos (por exemplo, terceiros assinando eventos).
- Necessidade de reprocessar pelo histórico de eventos, e não pelo estado no banco.

## Fontes

Consultadas em 17/12/2026.

- https://dool.egba.ba.gov.br/apifront/portal/edicoes/ultimas_edicoes.json: 27 itens entre "17/11/2026" e "17/12/2026", 6 com `"suplemento": 1`.
- https://dool.egba.ba.gov.br/html/23010.html: 783 itens `linkMateria`, 194 no caderno "LICITAÇÕES".
- https://dool.egba.ba.gov.br/html/23009.html: suplemento com 2 matérias.

As fontes dão o volume; a escolha entre as opções é de engenharia e não depende delas.
