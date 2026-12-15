---
name: portal-simples-nacional-pgdas-d
description: "Use quando precisar operar o Portal do Simples Nacional no dia a dia: acessar com código de acesso ou certificado, declarar o PGDAS-D do mês, gerar o DAS (inclusive em atraso), consultar declarações e extratos, retificar, entregar a DEFIS, ler o DTE-SN e consultar opção e pendências."
metadata:
  categoria: "Portais da Receita Federal e do Governo"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# Portal do Simples Nacional: PGDAS-D, DAS e DEFIS

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill Portal do Simples Nacional: PGDAS-D, DAS e DEFIS" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Fechamento mensal do cliente optante pelo Simples Nacional (ME ou EPP; para MEI use o PGMEI).
- Emissão de DAS em atraso ou segunda via.
- Consulta de situação: opção, pendências que impedem a opção, mensagens no DTE-SN.
- Entrega da DEFIS no início do ano.

## Entradas necessárias

1. CNPJ e forma de acesso: código de acesso do Simples (gerado no próprio portal com CNPJ, CPF do responsável e número do recibo de IRPF ou título de eleitor) ou certificado digital (e-CNPJ, e-CPF do responsável ou do contador com procuração).
2. Receita do PA por estabelecimento e atividade, com qualificações (ST, monofásico, ISS retido, exportação).
3. Folha de salários dos 12 meses anteriores, quando houver atividade com Fator R.
4. Regime de apuração do ano (competência ou caixa), escolhido na declaração do primeiro PA do ano.

## Passo a passo

### 1. Acesso

1. Entre no Portal do Simples Nacional > Simples - Serviços > Cálculo e Declaração > PGDAS-D e DEFIS.
2. Escolha código de acesso ou certificado digital. O contador com certificado próprio usa a procuração eletrônica outorgada no e-CAC para os serviços do Simples.

### 2. Declarar o mês (PGDAS-D)

1. Menu Declaração Mensal > Declarar/Retificar. Informe o PA no formato MMAAAA.
2. Se for o primeiro PA do ano, o sistema pede o regime de apuração (competência ou caixa). A escolha vale para o ano todo.
3. Informe a receita bruta do PA (mercado interno e, se houver, mercado externo).
4. Marque as atividades exercidas em cada estabelecimento e informe o valor de cada uma.
5. Marque as qualificações de cada valor: substituição tributária, tributação monofásica, retenção de ISS (com o município), exportação, imunidade ou isenção.
6. Quando houver atividade sujeita ao Fator R, informe a folha de salários pedida pelo sistema.
7. Clique em Calcular, confira o demonstrativo (alíquota efetiva por tributo e por atividade) e só então Transmitir.
8. Salve o recibo e o extrato da declaração na pasta do cliente.

### 3. Gerar o DAS

1. Menu Gerar DAS. Escolha o PA. Se estiver em atraso, informe a data em que o cliente vai pagar: o DAS sai com multa e juros calculados até essa data.
2. Confira o valor do DAS com o total da declaração e envie ao cliente com a data de vencimento.

### 4. Consultas úteis

- Consultar Declarações e Consultar Extrato: histórico de declarações e retificações de cada PA.
- No Portal, Simples - Serviços: Consulta Optantes (situação da opção), DTE-SN (Domicílio Tributário Eletrônico do Simples: termos de exclusão e intimações) e Parcelamento.
- Débitos do Simples já transferidos para a PGFN não aparecem para pagamento no PGDAS-D: use o Regularize (skill regularize-pgfn-divida-ativa).

### 5. DEFIS

Veja a skill defis-declaracao-anual-simples. No mesmo aplicativo, menu DEFIS > Declarar.

## Validações antes de concluir

- [ ] Receita do PA confere com documentos fiscais e contabilidade (skill pgdas-d-conferencia-de-receitas-e-retificacao).
- [ ] Regime de apuração do ano é o que o cliente escolheu.
- [ ] Qualificações de ST, monofásico e ISS retido conferidas.
- [ ] Recibo, extrato e DAS salvos; DAS enviado ao cliente com vencimento.
- [ ] DTE-SN lido no mês (termo de exclusão tem prazo de defesa contado da ciência).

## Prazos

- PGDAS-D e DAS: até o dia 20 do mês seguinte ao PA (Resolução CGSN 140/2018).
- DEFIS: até 31 de março do ano seguinte ao ano-calendário, salvo situações especiais.
- Atraso na entrega do PGDAS-D gera multa de 2% ao mês-calendário sobre os tributos declarados, limitada a 20%, com multa mínima (LC 123/2006, art. 38-A).

## Saída

    FECHAMENTO SIMPLES – [cliente] – PA [mm/aaaa]
    Regime de apuração: competência | caixa
    Receita do PA: R$ ____ (por atividade: ____)
    RBT12: R$ ____   Alíquota efetiva: ___%
    DAS: R$ ____   Vencimento: __/__/____
    Recibo nº ____   Arquivos salvos: [ ] recibo [ ] extrato [ ] DAS
    DTE-SN: sem mensagens | mensagem: ____

## Erros comuns

- Gerar o DAS sem transmitir a declaração (o DAS precisa da declaração do PA).
- Esquecer a folha de salários e o sistema aplicar o Anexo V.
- Não ler o DTE-SN e perder o prazo de defesa de termo de exclusão.
- Tentar pagar no PGDAS-D débito que já foi para a dívida ativa.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
