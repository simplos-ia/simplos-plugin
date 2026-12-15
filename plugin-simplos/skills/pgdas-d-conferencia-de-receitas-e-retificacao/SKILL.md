---
name: pgdas-d-conferencia-de-receitas-e-retificacao
description: "Use quando precisar conferir, antes de gerar o DAS ou na revisão periódica, se a receita declarada no PGDAS-D bate com as notas emitidas, o extrato e a contabilidade, se a segregação por anexo e qualificação (ST, monofásico, ISS retido, exportação) está certa, e para retificar o período e tratar a diferença (DAS complementar, restituição ou compensação)."
metadata:
  categoria: "Apuração de Tributos"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# PGDAS-D: conferência de receitas e retificação

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill PGDAS-D: conferência de receitas e retificação" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Todo mês, antes de transmitir o PGDAS-D do período de apuração (PA).
- Na revisão trimestral ou anual da carteira do Simples, e antes da DEFIS.
- Quando aparece divergência em malha do Simples, intimação ou aviso na Caixa Postal do Simples (DTE-SN).
- Quando o cliente descobre nota esquecida, nota cancelada declarada, ou erro de anexo/qualificação.

## Entradas necessárias

1. Extrato do PGDAS-D de cada PA a conferir (PDF do "Consultar Extrato" ou recibo da declaração).
2. Relação de documentos emitidos no PA: XML ou relatório de NF-e, NFC-e e NFS-e (incluindo canceladas, denegadas e notas de devolução recebidas).
3. Razão das contas de receita e de devoluções/cancelamentos do mesmo período.
4. Regime de apuração escolhido no ano (competência ou caixa). Se caixa, o relatório de recebimentos.
5. CNAEs e atividades exercidas, por estabelecimento (matriz e filiais declaram juntas, mas por estabelecimento dentro do PGDAS-D).
6. Para atividades com Fator R: folha de salários dos 12 meses anteriores (ver skill fator-r-simples-nacional).
7. Lista de produtos com ICMS-ST e com PIS/COFINS monofásico, e as NFS-e com ISS retido pelo tomador.

## Onde fazer

Portal do Simples Nacional (www8.receita.fazenda.gov.br/SimplesNacional) > Simples - Serviços > Cálculo e Declaração > PGDAS-D e DEFIS. Acesso com código de acesso do Simples ou certificado digital (também pelo e-CAC, com procuração eletrônica para o serviço do Simples).

## Passo a passo

### A. Conferência da receita

1. Monte uma tabela por PA com três colunas: receita declarada no PGDAS-D, receita dos documentos fiscais (autorizados menos cancelados) e receita contabilizada.
2. Nos documentos fiscais, exclua: notas canceladas no prazo, notas de remessa sem venda (conserto, demonstração, comodato, transferência), notas de devolução de compra e notas complementares só de imposto. Abata as devoluções de venda recebidas.
3. Se o regime é de caixa, a receita do PA é a recebida no mês, não a faturada. Confira com o extrato e o controle de contas a receber.
4. Some por atividade e por estabelecimento. Diferença acima de centavos tem de ter explicação documentada.

### B. Conferência da segregação

Para cada atividade declarada, confira as qualificações marcadas no sistema:
- Revenda de mercadorias com ICMS já retido por substituição tributária: marcar "com substituição tributária" para o ICMS, para não pagar ICMS de novo no DAS.
- Produtos sujeitos à tributação concentrada (monofásica) de PIS/COFINS: marcar a tributação monofásica para PIS e COFINS.
- Serviços com ISS retido pelo tomador: marcar "com retenção" para o ISS, e conferir se o município de incidência informado está certo.
- Exportação de mercadorias ou serviços: informar como receita de exportação (fica sem PIS, COFINS, ICMS/IPI ou ISS conforme o caso).
- Atividades sujeitas ao Fator R: conferir se o sistema aplicou Anexo III ou V conforme a folha informada.
- Locação de bens móveis e outras situações com regra própria: conferir o anexo e as exclusões.

### C. Simulação do efeito

1. Recalcule o DAS do PA com os valores corretos (o próprio PGDAS-D faz o cálculo antes de transmitir; use a simulação ou uma planilha com a alíquota efetiva: (RBT12 × alíquota nominal − parcela a deduzir) ÷ RBT12).
2. Lembre que a receita de um PA entra na RBT12 dos 12 PAs seguintes: corrigir um mês pode mudar a alíquota efetiva dos meses posteriores. Liste os PAs afetados.

### D. Retificação

1. No PGDAS-D, entre em Declaração Mensal > Declarar/Retificar, informe o PA e refaça a declaração com os valores corretos. A nova declaração substitui a anterior.
2. Transmita e baixe o recibo e o extrato da retificadora.
3. Se o valor aumentou: gere o DAS do PA (Gerar DAS). Se o vencimento já passou, o DAS sai com multa e juros.
4. Se o valor diminuiu e o DAS anterior já foi pago: o excedente fica como pagamento a maior. Peça restituição ou compensação no Portal do Simples, em Restituição e Compensação, depois de a retificadora estar processada.
5. Repita para os PAs seguintes cuja RBT12 mudou.
6. Se o débito do PA já está em parcelamento, em cobrança, inscrito em dívida ativa ou foi objeto de lançamento de ofício, a retificação pode não produzir efeito sobre esse débito: leia o aviso do sistema e confira a situação antes.

## Validações antes de concluir

- [ ] Receita declarada = documentos autorizados − cancelamentos − devoluções (ou recebimentos, no regime de caixa).
- [ ] Nenhuma nota cancelada ou de remessa entrou como receita.
- [ ] Qualificações de ST, monofásico, ISS retido e exportação conferidas item a item.
- [ ] Efeito na RBT12 dos meses seguintes avaliado.
- [ ] Recibo da retificadora salvo na pasta do cliente com o motivo da retificação.
- [ ] Débito anterior não estava parcelado, inscrito em dívida ativa ou lançado de ofício.

## Prazos

- PGDAS-D e DAS: até o dia 20 do mês seguinte ao PA (Resolução CGSN 140/2018). Quando o dia 20 não é dia útil, confira a regra de prorrogação no calendário do Portal do Simples.
- Restituição e compensação de pagamento a maior: dentro do prazo de 5 anos contados do pagamento (CTN, art. 168).

## Base legal

- LC 123/2006 (Simples Nacional): arts. 18 (cálculo e segregação de receitas) e 38-A (multa por atraso na entrega).
- Resolução CGSN 140/2018: regras de declaração, retificação, restituição e compensação. Consulte o texto compilado no Portal do Simples.

## Saída

    CONFERÊNCIA PGDAS-D – [cliente] – PA [mm/aaaa]
    Receita declarada:            R$ ______
    Receita documentos fiscais:   R$ ______
    Receita contabilizada:        R$ ______
    Diferença e causa:            ______________________
    Segregação (ST / monofásico / ISS retido / exportação / Fator R): OK | Ajustar: ____
    Efeito no DAS do PA:          R$ ______ (a pagar | pago a maior)
    PAs seguintes afetados (RBT12): ______
    Ação: [ ] retificar [ ] DAS complementar [ ] pedir restituição/compensação [ ] nada a fazer
    Evidências anexadas: ______

## Erros comuns

- Declarar a receita do faturamento quando o cliente optou pelo regime de caixa (ou o contrário).
- Esquecer de marcar ST ou monofásico e pagar ICMS ou PIS/COFINS em dobro no DAS.
- Declarar ISS retido sem marcar a retenção, pagando o ISS duas vezes.
- Retificar só o mês do erro e esquecer que a RBT12 dos meses seguintes mudou.
- Pedir restituição antes de a retificadora estar processada.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
