# Como contribuir

Obrigado pelo interesse no Atalaia. O projeto está em planejamento; as histórias do [backlog](docs/planning/backlog.md) viram issues, e as marcadas com `good first issue` são um bom começo.

## Idioma

Tudo no repositório é em português: issues, PRs, ADRs, documentação e nomes do domínio no código (`edicao`, `materia`, `ato`, `orgao`). O tipo do commit segue o padrão em inglês (veja abaixo).

## Fluxo

1. **Issue primeiro.** Toda mudança nasce de uma issue com milestone. Para uma ideia nova, abra uma issue com o modelo de história de usuário.
2. **Uma branch por issue**, no formato `tipo/numero-descricao`, por exemplo `feat/15-cache-de-materias`.
3. **Commits no padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/)**, com o tipo em inglês (`feat`, `fix`, `docs`, `test`, `chore`, `refactor`) e a descrição em português: `feat: guarda o hash de cada matéria`.
4. **PR pequeno**, que fecha a issue (`Closes #15`), com o CI verde e o CHANGELOG atualizado. A main é protegida e recebe só squash merge.

## Decisões

Decisão relevante vira ADR em [docs/adr/](docs/adr/README.md), no formato MADR, numerada. Toda ADR tem a seção "Fontes", com o trecho citado entre aspas, o link e a data da consulta. Dúvida jurídica vira pergunta aberta na ADR; o projeto é ferramenta técnica.

## Regras da coleta

O DOOL é um site público mantido pelo Estado. Ao mexer na coleta:

- uma requisição por vez, com pausa, timeout e poucas tentativas;
- nada é baixado duas vezes: o cache vem primeiro;
- nada de login, cadastro ou contorno de bloqueio;
- nunca desligue a verificação de certificado (ver ADR 0004).

## Dados pessoais

- Não suba ao repositório texto do DOE com nomes, CPF ou matrícula. Fixtures de teste usam matérias sem dados pessoais ou com pseudônimos.
- O conjunto rotulado guarda ids, hashes, posições e rótulos, nunca o texto da matéria.
- Issues que tocam dados pessoais levam o label `lgpd` e seguem a [ADR 0002](docs/adr/0002-dados-pessoais-e-base-legal.md).

## Qualidade

- Valores monetários sempre em `Decimal`, nunca `float`.
- Preços de modelos de linguagem só entram em `config/precos.yaml` com o link da página oficial do provedor e a data.
- Nada de segredos no repositório: use `.env` (fora do git).

## Changelog

O [CHANGELOG.md](CHANGELOG.md) segue o formato [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e é atualizado no próprio PR, na seção "Não publicado".
