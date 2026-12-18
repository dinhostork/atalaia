# Changelog

Todas as mudanças relevantes do projeto ficam registradas aqui.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), e o projeto adota o [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não publicado]

### Adicionado

- Backlog com milestones F0 a F5, histórias de usuário, labels e estimativa (docs/planning/backlog.md).
- ADRs propostas: 0001 escopo do MVP, 0002 dados pessoais e base legal, 0003 Celery com Redis em vez de Kafka, 0004 coleta pela versão HTML, matéria por matéria.
- Pedido de acesso à informação à EGBA (docs/planning/pedido-lai.md).
- README, licença MIT, guia de contribuição, política de segurança e código de conduta.
- Modelos de issue (história de usuário e bug) e de pull request.
- CI mínimo que confere a estrutura das ADRs e os links internos da documentação.

### Alterado

- ADR 0004 (coleta pela versão HTML, matéria por matéria) aceita, com as respostas às perguntas abertas:
  - o teste de contrato diário roda na VPS como tarefa do Celery beat e abre a issue com um token fine-grained limitado ao repositório; o GitHub Actions não acessa o DOOL;
  - os alertas mostram trechos curtos com link para a fonte, sem republicar a edição, até a resposta da EGBA ao pedido de acesso à informação;
  - edições com mais de 30 dias podem ser coletadas enquanto a árvore existir (existe em 2025, não em 2015), e o gold set pode usar edições de 2025 e 2026;
  - matérias que o DOOL entrega em PDF, sem login, são guardadas brutas com o `Content-Type`; a extração de texto delas entra na normalização (US-17).
- ADR 0004: o exemplo de item da árvore agora reproduz o HTML real, que tem atributos sem espaço entre si.
- Backlog: critérios das US-14, US-15, US-16, US-17 e US-20 ajustados às respostas da ADR 0004.
