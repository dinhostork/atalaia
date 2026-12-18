---
status: proposta
data: 2026-12-17
decisores: mantenedor
---

# 0002. Dados pessoais e base legal

Esta ADR registra decisões técnicas de projeto. Não é parecer jurídico. As dúvidas de interpretação estão em "Perguntas abertas", para decisão do mantenedor.

## Contexto e problema

O DOE-BA publica dados pessoais todos os dias: nomes e matrículas em nomeações, exonerações e aposentadorias; nomes de pregoeiros, secretários e fiscais que assinam os atos; nomes de candidatos em convocações. Até os títulos da árvore de matérias às vezes trazem o nome de uma pessoa. Os tipos do MVP (ADR 0001) têm poucos dados pessoais nos campos, mas o texto bruto que o Atalaia guarda tem muitos.

Para a LGPD, o Atalaia trata dados pessoais. O art. 5º define:

> "X - tratamento: toda operação realizada com dados pessoais, como as que se referem a coleta, produção, recepção, classificação, utilização, acesso, reprodução, transmissão, distribuição, processamento, arquivamento, armazenamento, eliminação, avaliação ou controle da informação, modificação, comunicação, transferência, difusão ou extração;"

Coletar, armazenar, classificar e extrair são todas operações da lista. A questão é sob qual fundamento, com que limites e com que salvaguardas.

## O que a lei diz

**Exceções do art. 4º.** A lei não se aplica ao tratamento "realizado para fins exclusivamente: a) jornalístico e artísticos; ou b) acadêmicos, aplicando-se a esta hipótese os arts. 7º e 11 desta Lei;". O Atalaia serve a fornecedores e candidatos, não só a jornalistas e pesquisadores, então esta ADR não conta com a exceção.

**Dados de acesso público (art. 7º).**

> "§ 3º O tratamento de dados pessoais cujo acesso é público deve considerar a finalidade, a boa-fé e o interesse público que justificaram sua disponibilização."

> "§ 6º A eventual dispensa da exigência do consentimento não desobriga os agentes de tratamento das demais obrigações previstas nesta Lei, especialmente da observância dos princípios gerais e da garantia dos direitos do titular."

> "§ 7º O tratamento posterior dos dados pessoais a que se referem os §§ 3º e 4º deste artigo poderá ser realizado para novas finalidades, desde que observados os propósitos legítimos e específicos para o novo tratamento e a preservação dos direitos do titular, assim como os fundamentos e os princípios previstos nesta Lei."

O § 4º trata de dados "tornados manifestamente públicos pelo titular". No DOE quem publica é a administração, não o titular, então o § 4º não parece se aplicar; o § 3º sim.

**Hipóteses do caput do art. 7º.** O caput diz que o tratamento "somente poderá ser realizado nas seguintes hipóteses" e lista dez incisos, entre eles o consentimento (I) e o legítimo interesse:

> "IX - quando necessário para atender aos interesses legítimos do controlador ou de terceiro, exceto no caso de prevalecerem direitos e liberdades fundamentais do titular que exijam a proteção dos dados pessoais;"

E o art. 10, § 1º: "Quando o tratamento for baseado no legítimo interesse do controlador, somente os dados pessoais estritamente necessários para a finalidade pretendida poderão ser tratados."

**Princípios do art. 6º**, que valem qualquer que seja a hipótese:

> "I - finalidade: realização do tratamento para propósitos legítimos, específicos, explícitos e informados ao titular, sem possibilidade de tratamento posterior de forma incompatível com essas finalidades;
> II - adequação: compatibilidade do tratamento com as finalidades informadas ao titular, de acordo com o contexto do tratamento;
> III - necessidade: limitação do tratamento ao mínimo necessário para a realização de suas finalidades, com abrangência dos dados pertinentes, proporcionais e não excessivos em relação às finalidades do tratamento de dados;"

Também: "VI - transparência" e "VII - segurança: utilização de medidas técnicas e administrativas aptas a proteger os dados pessoais de acessos não autorizados e de situações acidentais ou ilícitas de destruição, perda, alteração, comunicação ou difusão;".

**Término e eliminação.** Art. 15: o tratamento termina com a "verificação de que a finalidade foi alcançada ou de que os dados deixaram de ser necessários ou pertinentes ao alcance da finalidade específica almejada". Art. 16: os dados "serão eliminados após o término de seu tratamento", com exceções, entre elas "IV - uso exclusivo do controlador, vedado seu acesso por terceiro, e desde que anonimizados os dados."

**Dados anonimizados.** Art. 12: "Os dados anonimizados não serão considerados dados pessoais para os fins desta Lei, salvo quando o processo de anonimização ao qual foram submetidos for revertido, utilizando exclusivamente meios próprios, ou quando, com esforços razoáveis, puder ser revertido."

**Dados sensíveis.** Art. 5º, II, inclui "dado referente à saúde". Atos de pessoal podem trazer licença médica ou aposentadoria por invalidez; esses atos estão fora do MVP.

**Direitos do titular.** Art. 18: confirmação da existência de tratamento, acesso, correção, "anonimização, bloqueio ou eliminação de dados desnecessários, excessivos ou tratados em desconformidade com o disposto nesta Lei", entre outros. § 2º: "O titular pode opor-se a tratamento realizado com fundamento em uma das hipóteses de dispensa de consentimento, em caso de descumprimento ao disposto nesta Lei."

## Fatores de decisão

- A finalidade da publicação no DOE é dar publicidade aos atos da administração; o Atalaia mantém essa finalidade ao avisar sobre licitações, contratos e concursos.
- O projeto não pode virar um buscador de pessoas.
- O texto bruto é necessário para validar cada alerta e reproduzir a avaliação.
- O gold set é público, no GitHub.
- O texto dos atos passa por um LLM de um provedor externo.

## Opções consideradas

1. **Finalidade restrita a atos da administração, minimização no que sai e texto bruto guardado com acesso restrito.**
2. Guardar só os campos extraídos e descartar o texto bruto logo após a extração.
3. Indexar o texto completo com busca aberta, como um buscador de diário oficial.

## Decisão

Opção 1, com as regras abaixo.

### Finalidade

O Atalaia trata dados do DOE-BA para uma finalidade declarada no README: **avisar sobre licitações, contratos e concursos publicados pelo Estado da Bahia e medir o acerto desses avisos**. Não há finalidade de perfil, busca ou monitoramento de pessoas.

### O que sai (alertas, API, e-mail, Telegram)

- Os campos extraídos dos três tipos do MVP não incluem nome de pessoa natural, CPF nem matrícula. Exceção pendente: contratada pessoa física ou MEI (pergunta aberta 3).
- O `trecho_fonte` mostrado no alerta passa por mascaramento de CPF (`***.456.789-**`) e de matrícula antes de sair. A checagem de trecho literal roda sobre o texto original, antes do mascaramento.
- Nenhuma busca aberta por nome ou texto livre no MVP. A API filtra alertas por tipo, órgão, data e campos estruturados.
- O resumo do alerta é gerado a partir dos campos, não do título da árvore (que pode ter nome de pessoa).
- Todo alerta tem o link da matéria no DOOL e o aviso de que não substitui a publicação oficial.

### O que fica guardado

- O HTML bruto de cada matéria e da árvore fica no MinIO, sem acesso público, com credenciais só do serviço. É o que permite validar e reprocessar.
- Logs e mensagens de erro não contêm o texto das matérias, só ids e hashes.
- Retenção proposta (pergunta aberta 4): HTML bruto e texto normalizado por 24 meses; matérias citadas pelo gold set enquanto o conjunto existir; alertas por 24 meses; dados de conta do usuário até o pedido de exclusão.

### Gold set público

- Guarda `edicao_id`, `materia_id`, o hash do texto normalizado, offsets, tipo e campos esperados. Não guarda o texto da matéria.
- Campos que seriam nome de pessoa natural não entram no arquivo público.
- Quem quiser reproduzir baixa as matérias do DOOL pelos ids, com o próprio coletor.

### LLM

- Só vão ao LLM as matérias que o filtro aponta como candidatas aos tipos do MVP, nunca a edição inteira.
- CPF e matrícula são mascarados antes do envio. Nomes de signatários continuam no texto (fazem parte do ato).
- O provedor e o modelo são escolhidos por configuração; a escolha registra os termos de uso de dados do provedor (link e data), lidos na hora da escolha.

### Direitos do titular

- O README e o SECURITY.md indicam um contato para pedidos sobre dados pessoais (art. 18).
- Um pedido de remoção é atendido apagando a matéria do cache e do gold set, mesmo que ela continue no DOOL.

### Fora do MVP, com regra já definida

- Atos de pessoal e alertas por nome (ADR 0001). Quando entrarem: só o próprio nome do usuário, com verificação, ou agente público no exercício do cargo, e uma nova ADR.

## Consequências

**Positivas**

- A saída do Atalaia não expõe mais dados pessoais que o necessário para a finalidade, e expõe menos que o próprio DOE.
- A avaliação continua reproduzível sem publicar o texto das matérias.

**Negativas**

- Reproduzir a avaliação exige baixar as matérias do DOOL, o que depende do site continuar no ar.
- O mascaramento precisa de testes próprios: um CPF que escapa sai no alerta.
- Guardar o HTML bruto por 24 meses mantém dados pessoais no armazenamento; o acesso restrito e a retenção são as salvaguardas.

## Confirmação

- Testes do mascaramento com CPFs e matrículas em formatos variados.
- Teste que falha se um campo de saída dos tipos do MVP casar com padrão de CPF.
- Revisão desta ADR quando a Fase 2 trouxer atos de pessoal.

## Perguntas abertas

Todas para decisão do mantenedor.

1. **Qual é a hipótese do caput do art. 7º?** O § 3º diz como tratar dados de acesso público e o § 7º permite novas finalidades, mas o caput diz que o tratamento "somente poderá ser realizado nas seguintes hipóteses". Os §§ 3º e 7º bastam ou o Atalaia precisa se apoiar também numa hipótese do caput, como o legítimo interesse (inciso IX, com os limites do art. 10)? Se for o legítimo interesse, vale registrar a ponderação entre o interesse do projeto e os direitos dos titulares num documento à parte.
2. **Quem é o controlador?** O mantenedor que roda a instância pública? Quem roda outra instância do código aberto passa a ser controlador da própria instância? Isso muda o texto do README e do SECURITY.md.
3. **Contratada pessoa física ou MEI.** A razão social de um MEI costuma ser o nome da pessoa, e o extrato pode trazer CPF. Proposta: guardar e mostrar a razão social como publicada (o contrato é público e o interesse público está no contratado), mascarar o CPF e não incluir a razão social de MEI no gold set público. Decisão sua.
4. **Retenção.** Os 24 meses são uma proposta técnica, sem base na lei; a lei pede a eliminação quando a finalidade for alcançada (art. 15, I). Defina o prazo.
5. **Envio ao LLM e transferência internacional.** Mandar o texto de um ato com nomes de signatários a um provedor fora do Brasil pode ser transferência internacional de dados pessoais, que o art. 33 só permite em casos listados (países com proteção adequada, cláusulas contratuais, entre outros). Esta ADR só mascara CPF e matrícula antes do envio. Isso basta, ou é preciso escolher o provedor também pelos mecanismos do art. 33?
6. **Convocações de concurso** (ver ADR 0001): alertar sem listar nomes, ou deixar fora do MVP?

## Fontes

- Lei 13.709/2018 (LGPD), texto compilado no Planalto: https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm. Consultado em 17/12/2026. O site do Planalto fechou a conexão a partir da máquina de trabalho; o texto literal acima foi copiado da norma atualizada publicada pela Câmara dos Deputados (https://www2.camara.leg.br/legin/fed/lei/2018/lei-13709-14-agosto-2018-787077-normaatualizada-pl.html, consultada em 17/12/2026) e conferido em trechos curtos com a página do Planalto. **Conferir no Planalto antes de aceitar esta ADR.**
- Dispositivos citados: art. 4º, II; art. 5º, II e X; art. 6º, I, II, III, VI e VII; art. 7º, caput, IX e §§ 3º, 4º, 6º e 7º; art. 10, § 1º; art. 12; art. 15, I; art. 16, IV; art. 18, caput e § 2º; art. 33.
- DOOL, consultado em 17/12/2026: a árvore https://dool.egba.ba.gov.br/html/23010.html tem itens cujo título traz nome de pessoa (por exemplo, um "EDITAL DE CONVOCAÇÃO" seguido de um nome) e 486 matérias em pastas "Portarias"; a matéria https://dool.egba.ba.gov.br/apifront/portal/edicoes/publicacoes_ver_conteudo/1374709 (aviso de licitação) termina com o nome da pregoeira.

A lei não decide sozinha as perguntas abertas 1 a 5; elas dependem de interpretação.
