---
name: acrescimos-moratorios-tributos-federais
description: "Use quando precisar calcular multa de mora (0,33% ao dia, limitada a 20%) e juros Selic de DARF ou tributo federal pago depois do vencimento, conferir com o Sicalc ou com o DARF da DCTFWeb, e explicar ao cliente o total a pagar na data escolhida."
metadata:
  categoria: "Apuração de Tributos"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# Multa e juros de mora de tributos federais

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill Multa e juros de mora de tributos federais" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Cliente vai pagar DARF (IRPJ, CSLL, PIS, COFINS, IRRF, INSS da DCTFWeb, IPI) depois do vencimento.
- Conferir o valor de um DARF emitido pelo Sicalc ou pela DCTFWeb.
- Orçar para o cliente quanto custa atrasar uma guia.

Não use para o DAS do Simples (o PGDAS-D calcula) nem para débitos já inscritos em dívida ativa (encargos da PGFN são outros: use o Regularize).

## Entradas necessárias

1. Tributo e código de receita (ou o DARF original).
2. Período de apuração e data de vencimento original.
3. Valor principal.
4. Data em que o cliente vai pagar.
5. Taxa Selic mensal de cada mês do atraso: tabela "Taxa de juros Selic" publicada no site da Receita Federal (gov.br/receitafederal > Pagamentos e Parcelamentos > Taxa de juros Selic).

## Regra (Lei 9.430/1996, art. 61)

- Multa de mora: 0,33% por dia de atraso, contada a partir do primeiro dia seguinte ao vencimento até o dia do pagamento, limitada a 20%.
- Juros de mora: soma da Selic mensal de cada mês a partir do mês seguinte ao do vencimento até o mês anterior ao do pagamento, mais 1% no mês do pagamento. Se o pagamento ocorre no mesmo mês do vencimento, não há juros; se ocorre no mês seguinte, os juros são de 1%.
- A multa e os juros incidem sobre o principal. Multa não incide sobre juros.
- Denúncia espontânea não afasta a multa de mora de tributo já declarado e pago com atraso (Súmula 360 do STJ).

## Passo a passo

1. Conte os dias de atraso: do dia seguinte ao vencimento até a data do pagamento, inclusive.
2. Multa = principal × mínimo(dias × 0,33%; 20%). A multa chega a 20% com 61 dias de atraso (61 × 0,33% = 20,13%).
3. Juros = principal × (soma das Selic mensais dos meses entre o vencimento e o pagamento, excluídos esses dois meses + 1%).
4. Total = principal + multa + juros.
5. Emita o DARF oficial: tributo declarado na DCTFWeb, emita pela própria DCTFWeb (Emitir Guia, com a data de pagamento). Demais casos, use o Sicalc Web (Programa para emissão de DARF, no site da Receita), informando código, PA, vencimento e data de pagamento.
6. Compare o seu cálculo com o DARF emitido. Diferença de centavos é arredondamento; diferença maior, revise datas e Selic.

## Exemplo para conferir a lógica

Principal R$ 1.000,00, vencimento em 20 de março, pagamento em 15 de maio.
- Dias de atraso: 11 dias de março (21 a 31) + 30 de abril + 15 de maio = 56 dias. Multa = 56 × 0,33% = 18,48% = R$ 184,80.
- Juros: Selic de abril (mês entre o vencimento e o pagamento) + 1% (maio). Se a Selic de abril foi x%, juros = R$ 1.000 × (x% + 1%).

## Validações antes de concluir

- [ ] Vencimento correto (feriado ou fim de semana: confira se o tributo antecipa ou prorroga).
- [ ] Dias contados a partir do dia seguinte ao vencimento.
- [ ] Multa travada em 20%.
- [ ] Selic tirada da tabela oficial da Receita, mês a mês.
- [ ] DARF emitido pelo sistema oficial, não digitado à mão.

## Saída

    ACRÉSCIMOS – [tributo/código] – PA [mm/aaaa]
    Vencimento: __/__/____   Pagamento: __/__/____   Dias de atraso: __
    Principal: R$ ____
    Multa (__ dias × 0,33%, máx. 20%): __% = R$ ____
    Juros (Selic __ + __ + 1%): __% = R$ ____
    Total: R$ ____   DARF emitido por: DCTFWeb | Sicalc
    Diferença para o DARF oficial: R$ ____

## Erros comuns

- Somar a Selic do mês do vencimento ou do mês do pagamento (no mês do pagamento é 1% fixo).
- Aplicar multa sobre juros.
- Usar Selic anual em vez da mensal acumulada.
- Usar este cálculo para débito em dívida ativa (encargo legal da PGFN é diferente).

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
