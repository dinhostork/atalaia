---
status: aceita
data: 2026-12-17
decisores: mantenedor
---

# 0004. Coleta pela versão HTML, matéria por matéria

## Contexto e problema

O Atalaia precisa ler todas as edições do DOE-BA, inclusive os suplementos, sem login, sem sobrecarregar o site e sem depender de leitura manual. O Diário Oficial On-Line (DOOL), da Empresa Gráfica da Bahia (EGBA), oferece cada edição em três formatos: HTML com "acesso sem cadastro", PDF (pede login) e versão jornal. Não há API pública documentada.

A questão é qual caminho de coleta usar, em que ritmo, como guardar o que foi baixado e como saber quando o site mudou.

## O que o DOOL mostrou em 17/12/2026

Todas as páginas abaixo foram abertas em 17/12/2026, entre 20h48 e 21h15 (horário de Brasília), a partir de uma máquina no Brasil, uma requisição por vez, com pelo menos 6 segundos de pausa, sem cookies e sem login, com o User-Agent `Atalaia/0.0 (+https://github.com/dinhostork/atalaia)`. Foram 21 requisições ao DOOL no total. Para responder à pergunta sobre o histórico, mais 9 requisições foram feitas no mesmo dia, entre 21h48 e 21h50, com as mesmas regras e pelo menos 7 segundos de pausa (seção "Edições com mais de 30 dias").

### Descoberta da edição do dia

A página inicial não traz o número nem o id da edição no HTML: o script `/theme/EGBA/js/home.js` busca os dados por três chamadas JSON.

| Chamada | O que devolve |
|---|---|
| `GET /apifront/portal/edicoes/edicoes_from_data.json` | As edições da data mais recente. Em 17/12/2026: `{"id": "23010", "data": "17/12/2026", "suplemento": 0, "numero": "24540", "tipo_edicao_id": "1", "tipo_edicao_nome": "Diário Oficial do Estado da Bahia", "capa": "1", "paginas": "112"}` |
| `GET /apifront/portal/edicoes/edicoes_from_data/AAAA-MM-DD.json` | As edições de uma data. Para 14/12/2026 (segunda-feira): `{"erro":true,"msg":"Edição não existente!","data":"2026-12-14","itens":[]}` |
| `GET /apifront/portal/edicoes/ultimas_edicoes.json` | As edições recentes, com `suplemento` e `suplemento_nome`. Em 17/12/2026 vieram 27 itens, de 17/11 a 17/12: 21 edições normais e 6 suplementos. |

O id interno é diferente do número: a edição nº 24.540 tem id 23010.

### Edições extras são suplementos

As abas "Edição Extra 1" e "Edição Extra 2" da página inicial são preenchidas com os itens de `suplemento = 1`, que têm o mesmo número da edição do dia e id próprio. Exemplos de `ultimas_edicoes.json`: a edição 24.536 (11/12/2026) tem id 22972 e dois suplementos, ids 22974 ("Suplemento") e 22975 ("Suplemento III"). A numeração dos suplementos pode pular (não há "Suplemento II" nesse dia).

Suplementos saem tarde: a árvore do suplemento 23009 (16/12/2026) tem `Last-Modified: Thu, 17 Dec 2026 00:12:25 GMT`, ou seja, 21h12 de 16/12 em Brasília. Esse suplemento tinha só 2 matérias.

### Dias de publicação

Nos 30 dias listados, houve edição de terça a sábado, com falhas: não houve edição em 21/11 (sábado) nem em 09/12 (quarta). O site diz que "O Diário Oficial do Estado (DOE) possui cinco edições semanais", mas o calendário não é fixo. O coletor não deve presumir dias; deve perguntar ao DOOL.

### Árvore de matérias

`/ver-html/<id>/` é só a moldura. O script `/theme/EGBA/js/visualizacoes/html.js` faz duas coisas:

1. chama `GET /apifront/portal/edicoes/edicao_disponivel/<id>` e só segue se `erro` for `false` (para a edição 23010 a resposta foi `{"erro":false,"msg":"Edição indisponível","itens":[]}`: a mensagem não bate com o campo `erro`, e o site só olha o campo);
2. carrega a árvore de um arquivo estático, `GET /html/<id>.html`.

A árvore da edição 23010 tem 783 itens `a.linkMateria`, numa hierarquia explícita de pastas (`span.folder`): caderno, seção, órgão, unidade e espécie, com 2 a 6 níveis. Contagem por caderno, lida da hierarquia (não da ordem):

| Caderno | Matérias |
|---|---|
| EXECUTIVO | 573 |
| LICITAÇÕES | 194 |
| MUNICÍPIOS | 15 |
| DIVERSOS | 1 |

O caderno Licitações tem seções próprias: CONTRATOS (95), OUTROS EXPEDIENTES (54), AVISOS DE LICITAÇÃO (19), RESULTADOS E HOMOLOGAÇÕES (16), DISPENSA E INEXIGIBILIDADE (9) e RECURSOS (1). A última pasta antes da matéria é a espécie: "Resumo De Contrato", "Termo Aditivo De Prazo", "Pregão Eletrônico", "Dispensa De Licitação" e assim por diante.

Cada matéria é assim na árvore:

```html
<a class="linkMateria" identificador="1374999" pagina=""data-id="1380910" data-protocolo="1265481"data-materia-id="1374999"> #1265481 - Portarias - GAB</a>
```

- O trecho acima é copiado do arquivo: faltam espaços entre `pagina` e `data-id` e entre `data-protocolo` e `data-materia-id`, em todos os itens das árvores de 2026 e de 2025. O `html.parser` do Python lê os seis atributos mesmo assim, mas o parser da árvore precisa de teste com o HTML real, não com uma versão limpa.
- `identificador` é sempre igual a `data-materia-id`; os três ids (`data-materia-id`, `data-id`, `data-protocolo`) são únicos na edição.
- `pagina` vem preenchido nas matérias de Licitações, Municípios e Diversos e vazio nas 573 do Executivo. Na árvore de 12/06/2025 vem vazio em todas as 488 matérias.
- O título do item muitas vezes é o nome do arquivo enviado (por exemplo `Integracao_RHBAHIA_Z501152089_202600907640`) e às vezes traz nome de pessoa. Não serve como título do ato.
- O arquivo é estático e vem com `Last-Modified` e `ETag` (para 23010: `Last-Modified: Thu, 17 Dec 2026 05:24:57 GMT`, `ETag: "39cb0-662cd9cb9e137"`), o que permite requisição condicional.

### Conteúdo de cada matéria

Ao clicar num item, o site abre `GET /apifront/portal/edicoes/publicacoes_ver_conteudo/<materia-id>` (no `html.js`: `var link = BASE_URL + '/apifront/portal/edicoes/publicacoes_ver_conteudo/' + identificador;`). A resposta costuma ser HTML exportado do Word (`<meta name=Generator content="Microsoft Word 15 (filtered)">`), mas pode ser PDF (seção "Edições com mais de 30 dias"). O HTML vem sem estrutura comum entre órgãos, com quebras de linha no meio das frases e datas com espaços ("16 / 12 / 2026"). As três matérias abertas tinham de 6,5 KB a 15 KB e não trazem `ETag` nem `Last-Modified`.

O resumo do plano dizia que os atos "já chegam separados". Isso vale para a maior parte, mas não para todos:

- **Uma matéria pode ter mais de um ato.** A matéria 1374806 ("Edital Nº 201 e 202.2026", UESC) contém dois editais, o nº 201/2026 e o nº 202/2026.
- **O mesmo ato pode vir duas vezes.** O aviso do Pregão Eletrônico nº 009/2026 da SEFAZ aparece em dois itens, protocolos 1265258 e 1265259.
- **A pasta nem sempre acerta a espécie.** A matéria 1375127, na pasta "Resumo De Contrato", é um "RESUMO DO TERMO ADITIVO N°19/2026".
- **O cabeçalho do ato varia.** Exemplos reais: "AVISO DE LICITAÇÃO - Pregão Eletrônico Nº 009/2026", "RESUMO DE EDITAL - UESC Nº 201/2026 - Data: 16/12/2026", "GABINETE DO GOVERNADOR - RESUMO DO TERMO ADITIVO N°19/2026". O padrão "DECRETO Nº ... DE ..." do resumo vale para decretos, não para todos os atos.

### Horário de publicação

O site não informa o horário. O `Last-Modified` das árvores dá uma pista, não a resposta: em horário de Brasília, as árvores das edições de 10, 12, 15, 16 e 17/12 foram geradas entre 21h06 da véspera e 02h24 do dia da edição; a de 11/12 tem 16h19 do próprio dia, o que indica que a árvore pode ser regerada depois de publicada. O horário em que a edição aparece em `edicoes_from_data.json` precisa ser medido na F0.

### Edições com mais de 30 dias

A página inicial diz "Disponíveis as últimas 30 edições.", mas as chamadas que o site usa respondem para datas mais antigas. Consultas de 17/12/2026, entre 21h48 e 21h50:

| Data | `edicoes_from_data/<data>.json` | Árvore `/html/<id>.html` |
|---|---|---|
| 15/10/2026 | id 22698, nº 24.499, 78 páginas | 200, `Last-Modified: Thu, 15 Oct 2026 03:33:39 GMT` |
| 12/06/2025 | id 20174, nº 24.175, 78 páginas | 200, `Last-Modified: Thu, 12 Jun 2025 02:43:41 GMT`, 488 matérias |
| 12/03/2015 | id 6858, nº 21.654, 76 páginas | 404 |

A descoberta responde pelo menos até 2015, mas a árvore estática não existe para a edição de 2015. Entre 2015 e 2025 há um limite que não foi procurado: a US-16 mede até onde a árvore existe.

A árvore de 12/06/2025 tem a mesma hierarquia de pastas e os mesmos três ids da árvore de 2026 (EXECUTIVO 276, LICITAÇÕES 196, MUNICÍPIOS 16, sem DIVERSOS). Duas matérias dela foram abertas pela mesma chamada `publicacoes_ver_conteudo`, sem login:

- a 1152059 (aviso do Pregão Eletrônico nº 006/2025 da UNEB) veio em HTML do Word, como as de 2026;
- a 1152443 ("DECRETO FINANCEIRO Nº 56 DE 11 DE JUNHO DE 2025") veio em PDF: `Content-Type: application/pdf`, `Content-Disposition: inline;filename='downloaded.pdf'`, 3 páginas, com camada de texto.

Ou seja, o formato depende da matéria, não da data. Com duas matérias de 2025 e três de 2026 abertas, não dá para dizer com que frequência vem PDF. O PDF da matéria é diferente do PDF da edição, que pede login.

As horas de `Last-Modified` das duas árvores (23h43 de 11/06/2025 e 00h33 de 15/10/2026, em Brasília) estão dentro da faixa da seção "Horário de publicação".

### Certificado TLS incompleto

O servidor `dool.egba.ba.gov.br` envia o certificado do site (emitido por "GeoTrust TLS RSA CA G1") acompanhado do intermediário errado ("RapidSSL TLS RSA CA G1"). Navegadores completam a cadeia sozinhos; `curl` e `requests` falham com "unable to get local issuer certificate". O intermediário certo está no endereço indicado pelo próprio certificado (`http://cacerts.geotrust.com/GeoTrustTLSRSACAG1.crt`), é assinado pela raiz "DigiCert Global Root G2" e tem SHA-256 `C0:6E:30:7F:7C:FC:1D:32:FA:72:A4:C0:33:C8:7B:90:01:9A:F2:16:F0:77:5D:64:97:8A:2E:CA:6C:8A:23:0E` (vale até 02/11/2027).

### Outros fatos

- Servidor `Apache/2.4.52 (Ubuntu)`, aplicação CakePHP. O site grava cookies (`CAKEPHP`, `cookiesession1`), mas nenhuma das chamadas acima precisou deles.
- `https://dool.egba.ba.gov.br/robots.txt` não existe (devolve página de erro).
- A página inicial diz "Disponíveis as últimas 30 edições." e "Acervo disponível a partir de 30 de Junho de 2007." (busca por palavra). As datas com mais de 30 dias estão na seção "Edições com mais de 30 dias".
- O PDF de uma edição (cópia do DOE de 03/03/2026 hospedada em ba.gov.br) traz marcadores na camada de texto, como `<#E.G.B#1159695#1#1252643>`, e o rodapé "O Diário Oficial do Estado é comercializado exclusivamente pela Empresa Gráfica da Bahia." O significado dos números do marcador não foi verificado.

## Fatores de decisão

- Não sobrecarregar um site público, sem robots.txt e sem termos de uso publicados para acesso automatizado.
- Não usar login, cadastro nem contornar bloqueios.
- Reprodutibilidade: reprocessar qualquer edição sem baixar de novo.
- Detectar mudança no site no mesmo dia, antes de perder edições.
- Pouco texto a extrair: quanto mais limpo o texto de entrada, menos erro de segmentação e menos custo de LLM.

## Opções consideradas

1. **HTML matéria por matéria** (árvore `/html/<id>.html` + `publicacoes_ver_conteudo/<materia-id>`).
2. **PDF da edição** com extração de texto e segmentação por regex.
3. **Busca por palavra** do DOOL.
4. **Esperar uma API oficial** (pedido pela LAI) antes de coletar.

## Decisão

Opção 1, **HTML matéria por matéria**, com as regras abaixo.

### Fluxo

1. **Descobrir**: `edicoes_from_data/<data>.json` para a data alvo (e `ultimas_edicoes.json` para conferir buracos). Guardar cada item com `id`, `numero`, `data`, `suplemento`, `suplemento_nome`, `paginas`.
2. **Árvore**: `GET /html/<id>.html` com `If-None-Match` / `If-Modified-Since`. Cada versão diferente da árvore é guardada com hash; uma árvore regerada vira nova versão e a diferença (matérias novas ou removidas) é registrada.
3. **Matérias**: para cada `data-materia-id` que ainda não está no cache, `GET publicacoes_ver_conteudo/<materia-id>`. Guardar a resposta bruta (HTML ou PDF), o `Content-Type`, o SHA-256 dos bytes e os metadados da árvore (caminho de pastas, `data-id`, `data-protocolo`, `pagina`, título).
4. **Não usar** `edicao_disponivel` (a resposta da árvore já diz se a edição existe) nem cookies.

### Agenda

- Coleta principal de manhã, depois do horário medido na F0.
- Nova conferência da árvore (requisição condicional) no fim da tarde e às 22h30, para pegar suplementos e árvores regeradas.
- No dia seguinte, conferir de novo a data anterior, porque o suplemento pode sair à noite.

### Ritmo e tentativas

- Uma requisição por vez em todo o projeto (fila do Celery dedicada, com um único processo; ver ADR 0003).
- Pausa mínima de 5 segundos entre requisições, mais um intervalo aleatório de até 2 segundos. Uma edição como a de 17/12 (783 matérias) leva cerca de 80 minutos.
- Timeout de 30 segundos. No máximo 3 tentativas por URL, com espera de 30 s e depois 120 s.
- HTTP 403 ou 429, ou três falhas seguidas em URLs diferentes: a coleta para, registra o motivo e avisa o operador. Nada de trocar User-Agent, IP ou cabeçalhos para insistir.
- User-Agent: `Atalaia/<versão> (+https://github.com/dinhostork/atalaia)`.

### TLS

A verificação de certificado nunca é desligada. O repositório versiona o intermediário "GeoTrust TLS RSA CA G1" (certificado público) com a impressão digital SHA-256 acima, e o cliente HTTP monta a cadeia com as raízes do sistema mais esse intermediário. Se o servidor passar a enviar a cadeia certa, o arquivo extra deixa de ser necessário e o teste de contrato avisa.

### Cache e armazenamento

- Nada é baixado duas vezes: a chave do cache é o `data-materia-id` (as matérias não trazem `ETag`). Reprocessar lê do armazenamento.
- Conteúdo bruto no MinIO/S3, em `dool/edicoes/<id>/arvore/<sha256>.html` e `dool/materias/<materia-id>/<sha256>.<ext>`, com a extensão tirada do `Content-Type` (`html` ou `pdf`); metadados, `Content-Type` e hashes no PostgreSQL.
- O armazenamento bruto não é público (ver ADR 0002).

### PDF da edição fora da coleta, PDF de matéria guardado

O PDF da edição pede login, então não entra na coleta. Os marcadores `<#E.G.B#...>` ficam anotados como pista para um plano B, se o HTML deixar de existir, e só seriam usados com PDF obtido sem login.

A matéria que `publicacoes_ver_conteudo` entrega em PDF, sem login, é outra coisa: entra na coleta como qualquer matéria e é guardada bruta. A extração do texto dela fica com a normalização (US-17); até lá, a matéria fica guardada e marcada como não normalizada.

### Uso do conteúdo

Não há termos de uso publicados para o reuso automatizado do DOOL. Decisão do mantenedor em 17/12/2026:

- os alertas mostram trechos curtos do ato e o link para a matéria no DOOL;
- o Atalaia não republica a edição inteira, o PDF da edição nem o conteúdo bruto das matérias (o armazenamento bruto não é público);
- o README avisa que os alertas não substituem a publicação oficial e aponta o DOOL como fonte oficial;
- esta seção é revista quando a EGBA responder ao pedido de acesso à informação (US-07), que pergunta pelos termos de uso.

Esta é uma decisão de projeto sobre como usar o conteúdo, não um parecer jurídico.

### Histórico

- Edições anteriores aos últimos 30 dias podem ser coletadas pelo mesmo fluxo, com o mesmo ritmo, enquanto a árvore existir.
- O gold set da F2 pode usar edições de 2025 e 2026.
- A US-16 mede a partir de quando a árvore existe e registra o resultado nesta ADR.

### Consequências para as etapas seguintes

- **Segmentação** continua necessária, mas dentro da matéria: o padrão é "uma matéria, um ato", com um divisor por cabeçalho para matérias com vários atos.
- **Deduplicação** por hash do texto normalizado, para não gerar o mesmo alerta duas vezes.
- **Classificação**: a pasta da árvore é um sinal forte e barato para licitação e contrato, mas não decide sozinha; concursos e seleções não têm pasta própria (aparecem em "Atos Administrativos", "Outros" e "Portarias").
- **Validação de coerência**: o cabeçalho esperado depende da espécie; não existe um padrão único.

### Teste de contrato

- Em todo PR, sem rede: testes com fixtures salvas (os três JSON, uma árvore e matérias escolhidas sem dados pessoais) conferem o parser.
- Uma vez por dia, com rede: baixa a descoberta e a árvore do dia (e só algumas matérias), confere a estrutura (chaves do JSON, `ul#tree`, `a.linkMateria` com os três ids, hierarquia de pastas, `Content-Type` da matéria entre HTML e PDF, `Generator` do HTML) e o número de matérias. Se algo mudar, ou se a edição tiver zero matérias ou muito menos que a mediana das últimas edições do mesmo tipo, abre uma issue com o label `fonte:mudou`.
- A verificação diária roda na VPS, no Brasil, como tarefa agendada do Celery beat, com o mesmo cliente HTTP e as mesmas regras da coleta. Ela abre a issue pela API do GitHub com um token fine-grained limitado a este repositório e só à permissão Issues (leitura e escrita), com data de expiração. O token fica só na VPS, fora do repositório.
- O GitHub Actions não faz requisições ao DOOL: roda só os testes sem rede. Não há runner self-hosted.

## Consequências

**Positivas**

- Os atos chegam quase separados e com o órgão e a espécie de graça, o que barateia segmentação, classificação e custo de LLM.
- Tudo é reproduzível a partir do cache, com hash de cada versão.
- O ritmo é previsível: cerca de 800 requisições por edição, espaçadas.

**Negativas**

- A chamada `publicacoes_ver_conteudo` e a árvore estática não são API oficial e podem mudar sem aviso; o teste de contrato só reduz o tempo até a descoberta.
- A coleta de uma edição leva mais de uma hora.
- O HTML do Word varia por órgão e exige normalização cuidadosa.
- Algumas matérias vêm em PDF, o que pede um segundo caminho de extração de texto.
- Precisamos manter um certificado intermediário no repositório enquanto o servidor estiver mal configurado.
- O teste de contrato diário depende da VPS estar no ar, e o token do GitHub precisa ser renovado antes de expirar.

## Perguntas respondidas

Respondidas pelo mantenedor em 17/12/2026, quando a ADR foi aceita.

1. **Onde roda o teste de contrato diário?** A regra é coletar de uma máquina no Brasil, e os runners hospedados do GitHub rodam na Azure ou na AWS, sem garantia de região. Opções: (a) runner self-hosted na VPS, que a documentação do GitHub desaconselha para repositório público; (b) tarefa agendada (Celery beat) na VPS que abre a issue pela API do GitHub com um token restrito ao repositório, deixando no Actions só a parte sem rede. **Resposta: (b)**, detalhada em "Teste de contrato".
2. **Termos de uso.** Não há termos publicados para reuso automatizado do conteúdo do DOOL, e o PDF diz que o DOE "é comercializado exclusivamente pela Empresa Gráfica da Bahia". O Atalaia não republica a edição, mas mostra trechos dos atos com link para a fonte. **Resposta: seguir com trechos curtos e link para a fonte**, com o aviso do README, e rever quando a EGBA responder ao pedido de acesso à informação ([docs/planning/pedido-lai.md](../planning/pedido-lai.md)). Detalhes em "Uso do conteúdo".
3. **Histórico.** As datas com mais de 30 dias respondem em `edicoes_from_data/<data>.json` (testado até 2015); a árvore existe em 2025 e não em 2015; algumas matérias vêm em PDF. **Resposta: registrar esses fatos, guardar a matéria bruta com o `Content-Type`, levar a extração de PDF para a US-17 e permitir edições de 2025 e 2026 no gold set.** Detalhes em "Edições com mais de 30 dias", "PDF da edição fora da coleta, PDF de matéria guardado" e "Histórico".

## Fontes

Todas consultadas em 17/12/2026.

- Página inicial do DOOL, https://dool.egba.ba.gov.br/: "HTML Acesso sem Cadastro", "Versão PDF", "Versão Jornal", "Edição Extra 1", "Edição Extra 2", "Disponíveis as últimas 30 edições.", "Acervo disponível a partir de 30 de Junho de 2007.", "O Diário Oficial do Estado (DOE) possui cinco edições semanais".
- Script da página inicial, https://dool.egba.ba.gov.br/theme/EGBA/js/home.js: chamadas `'/apifront/portal/edicoes/edicoes_from_data.json'`, `'/apifront/portal/edicoes/edicoes_from_data/' + data + '.json'`, `'/apifront/portal/edicoes/ultimas_edicoes.json'` e montagem dos links `'/ver-html/' + edicao_id`.
- Respostas JSON: https://dool.egba.ba.gov.br/apifront/portal/edicoes/edicoes_from_data.json, https://dool.egba.ba.gov.br/apifront/portal/edicoes/ultimas_edicoes.json, https://dool.egba.ba.gov.br/apifront/portal/edicoes/edicoes_from_data/2026-12-14.json ("Edição não existente!"), https://dool.egba.ba.gov.br/apifront/portal/edicoes/edicao_disponivel/23010.
- Versão HTML da edição 23010, https://dool.egba.ba.gov.br/ver-html/23010/, e seu script, https://dool.egba.ba.gov.br/theme/EGBA/js/visualizacoes/html.js: `$('.sumario').load( BASE_URL + '/html/' + edicao + '.html'` e `'/apifront/portal/edicoes/publicacoes_ver_conteudo/' + identificador`.
- Árvores: https://dool.egba.ba.gov.br/html/23010.html (783 matérias) e https://dool.egba.ba.gov.br/html/23009.html (suplemento, 2 matérias); cabeçalhos `Last-Modified` de https://dool.egba.ba.gov.br/html/23000.html, `/html/22990.html`, `/html/22981.html`, `/html/22972.html` e `/html/22967.html`.
- Matérias: https://dool.egba.ba.gov.br/apifront/portal/edicoes/publicacoes_ver_conteudo/1374709 ("AVISO DE LICITAÇÃO - Pregão Eletrônico Nº 009/2026"), `/1375127` ("RESUMO DO TERMO ADITIVO N°19/2026") e `/1374806` ("Nº 201/2026" e "Nº 202/2026" na mesma matéria).
- Edições com mais de 30 dias (21h48 a 21h50): https://dool.egba.ba.gov.br/apifront/portal/edicoes/edicoes_from_data/2026-10-15.json (`"id":"22698"`, `"numero":"24499"`), `/edicoes_from_data/2025-06-12.json` (`"id":"20174"`, `"numero":"24175"`) e `/edicoes_from_data/2015-03-12.json` (`"id":"6858"`, `"numero":"21654"`); árvores https://dool.egba.ba.gov.br/html/22698.html (200), `/html/20174.html` (200, 488 matérias) e `/html/6858.html` (404).
- Matérias de 12/06/2025: https://dool.egba.ba.gov.br/apifront/portal/edicoes/publicacoes_ver_conteudo/1152059 (HTML, `<meta name=Generator content="Microsoft Word 15 (filtered)">`, "AVISO DE LICITAÇÃO - PREGÃO ELETRÔNICO Nº 006/2025") e `/1152443` (`Content-Type: application/pdf`, "DECRETO FINANCEIRO Nº 56 DE 11 DE JUNHO DE 2025").
- https://dool.egba.ba.gov.br/robots.txt: devolve página de erro.
- Cadeia TLS de `dool.egba.ba.gov.br:443` (via `openssl s_client`) e intermediário em http://cacerts.geotrust.com/GeoTrustTLSRSACAG1.crt.
- Cópia do DOE de 03/03/2026 (nº 24.346) em https://www.ba.gov.br/ouvidoria/sites/site-oge/files/2026-03/Regulamento%20LAI%20Estadual.pdf: rodapé "O Diário Oficial do Estado é comercializado exclusivamente pela Empresa Gráfica da Bahia." e marcadores `<#E.G.B#...>`.

- GitHub Docs, "Secure use reference", https://docs.github.com/en/actions/reference/security/secure-use: "self-hosted runners should almost never be used for public repositories on GitHub, because any user can open pull requests against the repository and compromise the environment."
- GitHub Docs, "GitHub-hosted runners", https://docs.github.com/en/actions/concepts/runners/github-hosted-runners: "These jobs can run on either Amazon Web Services (AWS) or Microsoft Azure."
- GitHub Docs, "Managing your personal access tokens", https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens: "Each token can be further limited to only access specific repositories for that user or organization.", "Each token is granted specific, fine-grained permissions" e "GitHub recommends that you use fine-grained personal access tokens instead of personal access tokens (classic)"; na tabela de permissões, "Issues" com `read` e `write`.

As fontes não decidiam as perguntas 1 e 2; elas foram decididas pelo mantenedor em 17/12/2026. A pergunta 3 foi respondida pelas consultas ao DOOL listadas acima.
