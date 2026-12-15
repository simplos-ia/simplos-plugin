---
name: irrf-folha-reducao-lei-15270
description: "Use quando precisar calcular e conferir o IRRF mensal de salários, pró-labore e outros rendimentos do trabalho a partir de janeiro de 2026: base, dedução legal ou desconto simplificado, tabela progressiva e a redução mensal que zera o imposto até R$ 5.000 de rendimento tributável, com exemplos, 13º e férias."
metadata:
  categoria: "Folha, eSocial e Trabalhista"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# IRRF na folha com a redução da Lei 15.270/2025

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill IRRF na folha com a redução da Lei 15.270/2025" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Folha e pró-labore de qualquer empresa a partir da competência janeiro de 2026.
- Conferência do holerite ou do cálculo do sistema de folha.
- Explicação ao cliente de por que o IRRF caiu ou zerou.

## Entradas necessárias

1. Rendimento tributável do mês (salário, horas extras, adicionais, comissões, pró-labore) pago pela mesma fonte.
2. INSS descontado no mês.
3. Número de dependentes e pensão alimentícia judicial ou por escritura.
4. Data do pagamento (o IRRF segue o regime de caixa: conta o mês do pagamento).

## Tabelas de 2026 (confirmadas na Receita Federal e em fontes oficiais; confira se houve mudança)

| Base de cálculo mensal | Alíquota | Parcela a deduzir |
|---|---|---|
| até R$ 2.428,80 | 0 | 0 |
| R$ 2.428,81 a R$ 2.826,65 | 7,5% | R$ 182,16 |
| R$ 2.826,66 a R$ 3.751,05 | 15% | R$ 394,16 |
| R$ 3.751,06 a R$ 4.664,68 | 22,5% | R$ 675,49 |
| acima de R$ 4.664,68 | 27,5% | R$ 908,73 |

Dedução por dependente: R$ 189,59. Desconto simplificado mensal: R$ 607,20 (alternativo às deduções legais; não se soma a elas).

Redução mensal (Lei 15.270/2025): rendimento tributável até R$ 5.000,00, redução de até R$ 312,89 (zera o imposto); de R$ 5.000,01 a R$ 7.350,00, redução = R$ 978,62 − 0,133145 × rendimento tributável; acima de R$ 7.350,00, sem redução. A redução nunca passa do imposto calculado.

## Passo a passo

1. Rendimento tributável (RT) = soma das verbas tributáveis pagas no mês pela fonte.
2. Deduções legais = INSS + R$ 189,59 × dependentes + pensão judicial. Compare com R$ 607,20 e use o maior.
3. Base = RT − dedução escolhida.
4. Imposto pela tabela = base × alíquota − parcela a deduzir (mínimo zero).
5. Redução calculada sobre o RT (não sobre a base).
6. IRRF = imposto pela tabela − redução (mínimo zero).
7. Compare com o holerite; diferença acima de centavos: revise RT, deduções e data de pagamento.

## Exemplo

Salário de R$ 6.000,00, INSS de R$ 641,51, sem dependentes. Dedução legal (641,51) maior que o simplificado (607,20): base R$ 5.358,49. Imposto: 5.358,49 × 27,5% − 908,73 = R$ 564,85. Redução: 978,62 − 0,133145 × 6.000 = R$ 179,75. IRRF: R$ 385,10.

## Casos especiais

- 13º salário: tributação exclusiva, em separado, com a tabela e a redução aplicadas ao 13º (confira a regra no Perguntas e Respostas da Receita e no sistema de folha).
- Férias: tributadas em separado no mês do pagamento.
- PLR: tabela própria anual, fora desta conta.
- Rendimentos de mais de uma fonte: cada fonte calcula sozinha; o ajuste é na declaração anual.

## Validações antes de concluir

- [ ] RT inclui todas as verbas tributáveis e exclui as isentas (diárias, ajuda de custo nos termos da lei, VT, FGTS).
- [ ] Usou o maior entre deduções legais e simplificado.
- [ ] Redução calculada sobre o RT e limitada ao imposto.
- [ ] IRRF no mês do pagamento (S-1210 com a data certa).

## Saída

    IRRF – [empregado/sócio] – pago em __/__/____
    RT: R$ ____ | Dedução: legal R$ ____ / simplificado R$ 607,20 -> usada R$ ____
    Base: R$ ____ | Imposto tabela: R$ ____ | Redução: R$ ____ | IRRF: R$ ____
    Holerite: R$ ____ | Diferença: R$ ____

## Erros comuns

- Calcular a redução sobre a base depois das deduções.
- Somar o desconto simplificado ao INSS.
- Usar a data da competência em vez da data do pagamento.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
