# Atalaia

Agente de código aberto que lê cada edição do Diário Oficial do Estado da Bahia (DOE-BA), separa os atos, extrai os campos com um modelo de linguagem, confere tudo contra o texto da fonte e entrega alertas estruturados sobre licitações, contratos e concursos.

O que o Atalaia quer mostrar não é o alerta em si, que outras ferramentas já dão, e sim quanto ele acerta e quanto custa: cada versão publica precisão e revocação por tipo de alerta, medidas num conjunto rotulado aberto, a taxa de trechos não encontrados na fonte e o custo por edição, por alerta e por consulta.

> **Aviso.** Os alertas do Atalaia não substituem a publicação oficial. Cada alerta aponta para a matéria no [Diário Oficial On-Line (DOOL)](https://dool.egba.ba.gov.br/), da Empresa Gráfica da Bahia, que é a fonte oficial.

## Situação

Em planejamento (milestone F0). Ainda não há código para rodar.

- [Backlog, milestones e histórias](docs/planning/backlog.md)
- [Registros de decisão (ADRs)](docs/adr/README.md)
- [Pedido de acesso à informação à EGBA](docs/planning/pedido-lai.md)

## Como vai funcionar

Coleta da versão HTML de acesso sem cadastro, matéria por matéria, com ritmo educado e cache → limpeza do texto → divisão em atos → filtro → extração com LLM → validação contra a fonte → entrega por e-mail, Telegram e API.

Nenhum alerta sai sem passar nas checagens: o trecho citado tem de existir no ato, e número, CNPJ, valor e datas têm de aparecer no texto e ter formato válido. Detalhes na [ADR 0004](docs/adr/0004-coleta-html-materia-por-materia.md).

## Dados pessoais

O DOE publica nomes e matrículas. O Atalaia trata esses dados só para avisar sobre atos da administração, não guarda nomes nos campos que entrega, mascara CPF e matrícula nos trechos e não oferece busca por pessoa. O conjunto rotulado público guarda ids e posições, não o texto das matérias. A decisão e as perguntas em aberto estão na [ADR 0002](docs/adr/0002-dados-pessoais-e-base-legal.md). Pedidos sobre dados pessoais: ver [SECURITY.md](SECURITY.md).

## Contribuindo

Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e o [Código de Conduta](CODE_OF_CONDUCT.md).

## Licença

[MIT](LICENSE).
