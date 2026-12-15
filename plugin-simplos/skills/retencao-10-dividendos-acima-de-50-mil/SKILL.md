---
name: retencao-10-dividendos-acima-de-50-mil
description: "Use quando a empresa (inclusive do Simples) vai pagar lucros ou dividendos a sócio pessoa física em 2026 ou depois: somar os pagamentos do mês por sócio, reter 10% sobre o total quando passar de R$ 50 mil, tratar a exceção dos lucros de 2025, informar no R-4010 da EFD-Reinf, conferir o código 1841 na DCTFWeb e pagar o DARF no prazo."
metadata:
  categoria: "Societário e Ciclo de Vida da Empresa"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# Retenção de 10% sobre lucros e dividendos acima de R$ 50 mil no mês

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill Retenção de 10% sobre lucros e dividendos acima de R$ 50 mil no mês" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Antes de cada pagamento de lucros ou dividendos a sócio pessoa física.
- No planejamento das distribuições do ano (datas e valores).
- Na conferência da EFD-Reinf e da DCTFWeb do mês em que houve distribuição.

## Entradas necessárias

1. Pagamentos de lucros do mês por sócio (data, valor, forma: transferência, crédito em conta corrente do sócio, entrega de bens, capitalização).
2. Ano de apuração do lucro e data e forma da aprovação da distribuição (ata, termo).
3. Residência fiscal do sócio (residente ou não residente).
4. Outras empresas do mesmo grupo pagando ao mesmo sócio (a conta é por empresa pagadora; informe o sócio sobre o efeito no ajuste anual).

## Regra (Lei 9.250/1995, art. 6º-A, incluído pela Lei 15.270/2025)

- Mesma empresa paga à mesma pessoa física residente mais de R$ 50.000,00 em lucros e dividendos no mesmo mês: retém 10% sobre o total pago no mês, sem deduções.
- Vários pagamentos no mesmo mês são somados; a retenção é recalculada a cada pagamento.
- Vale também para empresas do Simples Nacional, segundo o Perguntas e Respostas da Receita Federal sobre lucros e dividendos.
- Pela orientação da Receita, a capitalização de lucros conta como pagamento.
- Fora da retenção: lucros apurados até o ano-calendário 2025, com distribuição aprovada até 31/12/2025 (prazo discutido no STF, nas ADIs 7.912 e 7.914) e pagos nos termos do ato de aprovação. Confira a situação atual dessa exceção antes de aplicar.
- Não residentes: 10% sobre os lucros remetidos, com vencimento diário (no dia do fato gerador).

## Passo a passo

1. Some os pagamentos do mês por sócio.
2. Separe o que se enquadra na exceção de lucros até 2025 (com a ata de aprovação e o cronograma de pagamento).
3. Se o total sujeito passa de R$ 50.000,00, IRRF = 10% × total do mês (não só o excedente).
4. Pague ao sócio o líquido e registre: D Lucros a pagar / C Banco e C IRRF a recolher.
5. Na EFD-Reinf, R-4010 (pagamento a beneficiário pessoa física): rendimento bruto = total pago (inclusive isento); rendimento tributável = total do mês quando passar de R$ 50 mil; IRRF = 10%. Feche com o R-4099.
6. Na DCTFWeb, confira o débito no código 1841-01 (residentes) ou 1841-02 (não residentes) e emita o DARF.
7. Entregue ao sócio o informe com o IRRF retido; ele compensa no ajuste anual e no cálculo do imposto mínimo (IRPFM), se for o caso.

## Validações antes de concluir

- [ ] Soma mensal por sócio feita, inclusive capitalização.
- [ ] Exceção de lucros até 2025 documentada (ata e cronograma).
- [ ] R-4010 com rendimento bruto, tributável e IRRF corretos.
- [ ] Débito 1841 na DCTFWeb = 10% do total.
- [ ] DARF pago no vencimento.

## Prazos

- IRRF de residentes: vencimento no último dia útil do 2º decêndio do mês seguinte ao pagamento (orientação da Receita Federal publicada em 2026).
- IRRF de não residentes: no dia do fato gerador (DARF pelo Sicalc).
- EFD-Reinf: até o dia 15 do mês seguinte; DCTFWeb: último dia útil do mês seguinte.

## Saída

    RETENÇÃO DIVIDENDOS – [empresa] – [mm/aaaa]
    Sócio | Pagamentos do mês | Exceção 2025 | Sujeito | > R$ 50 mil? | IRRF 10%
    ____ | R$ ____ | R$ ____ | R$ ____ | sim/não | R$ ____
    R-4010 enviado: [ ]  DCTFWeb 1841: R$ ____  DARF venc. __/__/____

## Erros comuns

- Calcular 10% só sobre o que passa de R$ 50 mil.
- Esquecer de somar pagamentos do mesmo mês.
- Achar que o Simples está fora da regra.
- Fracionar pagamentos de forma artificial: planejamento de datas é legítimo, simulação não é.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
