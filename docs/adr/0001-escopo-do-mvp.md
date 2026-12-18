---
status: proposta
data: 2026-12-17
decisores: mantenedor
---

# 0001. Escopo do MVP: licitação, contrato e concurso

## Contexto e problema

Uma edição do DOE-BA tem centenas de matérias (783 na edição nº 24.540, de 17/12/2026) de dezenas de espécies: portarias de pessoal, decretos, resoluções, avisos de licitação, extratos de contrato, editais, atos de municípios e publicações de particulares. Extrair tudo seria caro, difícil de avaliar e cheio de dados pessoais.

O diferencial do Atalaia é publicar acerto e custo medidos num conjunto rotulado. Isso exige um escopo pequeno o bastante para rotular à mão, com tipos cujos campos dá para conferir no texto da fonte.

## Fatores de decisão

- Interesse de quem vai usar: fornecedores, candidatos de concurso e jornalistas.
- Campos conferíveis no texto: número, CNPJ, valor e data aparecem escritos no ato.
- Volume suficiente por edição para montar um gold set em poucas semanas.
- Pouco dado pessoal (ver ADR 0002).
- Custo de rotulagem: um mantenedor sozinho.

## Opções consideradas

1. **Três tipos: licitação, contrato e concurso/seleção.**
2. Só licitação e contrato.
3. Todos os tipos do plano (incluindo pessoal, normas e vigilância livre).
4. Vigilância livre por termo, sem tipos.

## Decisão

Opção 1. O MVP extrai e alerta três tipos, só dos cadernos **Executivo** e **Licitações**, das edições normais e dos suplementos.

| Tipo | Entra | Não entra no MVP | Campos |
|---|---|---|---|
| `licitacao` | Avisos de licitação (abertura, nova data, suspensão, revogação, anulação), dispensa e inexigibilidade | Resultados, homologações, atas de sessão e recursos | modalidade, número, órgão, objeto, valor estimado, data de abertura, evento |
| `contrato` | Resumo ou extrato de contrato e termo aditivo (de prazo, de valor ou ambos) | Apostila, distrato, rescisão, convênio, termo de reconhecimento de débito | órgão, contratada (razão social e CNPJ), objeto, valor, vigência (início, fim ou meses), número do contrato e do aditivo |
| `concurso` | Edital de concurso e de seleção pública (inclusive processo seletivo simplificado e REDA), prorrogação, retificação de edital e resultado final | Convocações e listas nominais de candidatos | órgão, cargos ou funções, vagas, prazo de inscrição, etapa |

Regras do escopo:

- **Enums fechados.** `tipo`, `especie`, `modalidade`, `evento` e `etapa` são listas fechadas no Pydantic. O que não cabe vira `outro` e não gera alerta.
- **Classificados, não alertados.** Matérias de Licitações fora do MVP (resultado, apostila, distrato e outras) são classificadas, para medir a confusão com os tipos do MVP, mas não geram alerta.
- **Municípios e Diversos ficam fora.** São coletados (o custo é baixo: 16 matérias em 17/12/2026), mas não extraídos. Os atos de prefeituras e câmaras têm formatos próprios e podem entrar depois, junto com uma fonte municipal como o Querido Diário.
- **Fase 2**: pessoal, normas (decretos e portarias normativas) e vigilância livre por órgão ou termo.
- **Alerta por nome de pessoa** fica fora do MVP. Quando entrar, só para o próprio nome do usuário ou para agente público no exercício do cargo (ver ADR 0002).

## Consequências

**Positivas**

- O caderno Licitações já separa CONTRATOS (95 matérias em 17/12/2026), AVISOS DE LICITAÇÃO (19) e DISPENSA E INEXIGIBILIDADE (9), então a linha de base por regras começa com um sinal forte.
- Os campos centrais (número, CNPJ, valor, data) são conferíveis literalmente no texto, o que sustenta as checagens da validação.
- Pouco dado pessoal nos campos extraídos.

**Negativas**

- Concursos e seleções não têm pasta própria: aparecem misturados em "Atos Administrativos", "Outros" e "Portarias" do Executivo. Esse tipo depende mais do classificador e terá menos exemplos por edição.
- A pasta da árvore às vezes erra a espécie (um termo aditivo na pasta "Resumo De Contrato"), então o classificador não pode confiar só nela.
- Quem acompanha atos de pessoal ou normas fica sem alerta até a Fase 2.

## Confirmação

- O guia de rotulagem (docs/rotulagem.md) define cada tipo e cada valor de enum com exemplos e casos de fronteira.
- O relatório de avaliação traz precisão, revocação e F1 dos três tipos e a matriz de confusão com `outro`.

## Perguntas abertas

1. **Convocação de aprovados.** Editais de convocação listam nomes de candidatos. A proposta é tratá-los como etapa do concurso sem listar nomes no alerta ("convocação publicada para o cargo X"), ou deixá-los fora do MVP. Decisão sua, junto com a ADR 0002.
2. **Contratada pessoa física ou MEI.** A razão social de um MEI costuma ser o nome da pessoa. Ver a pergunta correspondente na ADR 0002.

## Fontes

Consultadas em 17/12/2026.

- Árvore da edição nº 24.540 (id 23010), https://dool.egba.ba.gov.br/html/23010.html: 783 matérias, sendo 573 no caderno "EXECUTIVO", 194 em "LICITAÇÕES", 15 em "MUNICÍPIOS" e 1 em "DIVERSOS"; seções de Licitações "CONTRATOS", "OUTROS EXPEDIENTES", "AVISOS DE LICITAÇÃO", "RESULTADOS E HOMOLOGAÇÕES", "DISPENSA E INEXIGIBILIDADE" e "RECURSOS".
- Matéria https://dool.egba.ba.gov.br/apifront/portal/edicoes/publicacoes_ver_conteudo/1374709: "AVISO DE LICITAÇÃO - Pregão Eletrônico Nº 009/2026", com "Abertura: 12/01/2027, às 14h00min." e "Objeto: Prestação de serviços de manutenção predial".
- Matéria https://dool.egba.ba.gov.br/apifront/portal/edicoes/publicacoes_ver_conteudo/1375127: "RESUMO DO TERMO ADITIVO N°19/2026", na pasta "Resumo De Contrato", com "Valor global estimado: R$ 21.234,16".
- Matéria https://dool.egba.ba.gov.br/apifront/portal/edicoes/publicacoes_ver_conteudo/1374806: "RESUMO DE EDITAL - UESC Nº 201/2026", "Seleção Pública Simplificada para exercer a função de professor de LIBRAS", na pasta "Atos Administrativos".
- Lei 13.709/2018, art. 6º, III, para limitar os tipos que tocam dados pessoais (texto citado na ADR 0002).
- Plano do projeto, seção "Problema, público e tipos de alerta": tipos e campos do MVP. As afirmações do plano sobre projetos parecidos (Monitor Diário, Querido Diário, Ro-DOU) não foram conferidas de novo nesta ADR.

A fonte não decide as perguntas abertas.
