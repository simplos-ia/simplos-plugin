---
name: dctfweb-mit-conferencia-de-debitos
description: "Use quando for transmitir a DCTFWeb e emitir o DARF do mês para conferir se os débitos vindos do eSocial (INSS e IRRF da folha), da EFD-Reinf (retenções e CPRB) e do MIT (IRPJ, CSLL, PIS, COFINS, IPI e demais) batem com a folha, as notas e a contabilidade, e para corrigir na origem o que divergir."
metadata:
  categoria: "Obrigações Acessórias e SPED"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# DCTFWeb e MIT: conferência de débitos antes do DARF

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill DCTFWeb e MIT: conferência de débitos antes do DARF" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Todo mês, entre o fechamento do eSocial e da EFD-Reinf e o vencimento das guias (dia 20 para INSS e IRRF da folha).
- Quando o DARF da DCTFWeb vem com valor diferente do esperado.
- Antes de retificar uma DCTFWeb.

## Entradas necessárias

1. Resumo da folha do mês (por estabelecimento e lotação): INSS segurados, INSS patronal, RAT ajustado pelo FAP, terceiros, IRRF por código.
2. Totalizadores do eSocial: S-5001, S-5002, S-5003 e S-5011 (consulta no portal do eSocial ou no retorno do sistema de folha).
3. Fechamentos da EFD-Reinf (R-2099 e R-4099) com os totalizadores R-9001/R-9011 e R-9005/R-9015.
4. Apurações do MIT do mês (quando o cliente apura tributos que antes iam na DCTF: IRPJ, CSLL, PIS, COFINS, IPI, IOF, CIDE).
5. Créditos a abater: salário-família, salário-maternidade, retenções de 11% sofridas (Lei 8.212/1991, art. 31), compensações e suspensões judiciais.
6. Razão das contas de tributos a recolher.

## Onde fazer

e-CAC > Declarações e Demonstrativos > DCTFWeb (o MIT fica no mesmo serviço). Acesso com certificado digital ou conta gov.br do responsável, ou do contador com procuração eletrônica.

## Passo a passo

1. Confirme que o eSocial do mês foi fechado (S-1299) e que a EFD-Reinf foi fechada (R-2099 e R-4099). Sem fechamento, a DCTFWeb não recebe os débitos daquele módulo.
2. Na DCTFWeb, filtre o período de apuração e abra a declaração "em andamento".
3. Compare débito a débito:
   - Contribuição previdenciária dos segurados e patronal: DCTFWeb x S-5011 x resumo da folha.
   - IRRF sobre salários e pró-labore: DCTFWeb x S-5002/S-5003 (eventos S-1210 de pagamento) x resumo da folha. O IRRF entra pelo regime de caixa (data do pagamento informada no S-1210).
   - Retenções da Reinf: INSS retido (R-2010/R-2020) e IRRF/CSRF (R-4010/R-4020) x notas de serviço.
   - Tributos do MIT: x apuração do livro fiscal e da contabilidade.
4. Confira os créditos: salário-família e salário-maternidade vêm do eSocial; retenção de 11% sofrida vem da Reinf (R-2020 do prestador); compensações e suspensões precisam ser incluídas na DCTFWeb.
5. Divergiu? Corrija na origem: reabra o eSocial (S-1298), corrija e feche de novo; reabra a Reinf (R-2098), corrija e feche; ou edite a apuração do MIT. Não "acerte" a diferença manualmente na DCTFWeb.
6. Transmita a DCTFWeb e emita o DARF numerado. Confira o total do DARF com a planilha e com o razão.
7. Salve recibo e DARF e lance a provisão e o pagamento na contabilidade.

## Validações antes de concluir

- [ ] eSocial e Reinf fechados, MIT encerrado.
- [ ] Cada débito da DCTFWeb confere com a origem e com o razão.
- [ ] Créditos (família, maternidade, retenções) abatidos.
- [ ] DARF emitido pela DCTFWeb com o valor conferido.
- [ ] Recibo e DARF salvos.

## Prazos

- DCTFWeb mensal (com o MIT): até o último dia útil do mês seguinte ao dos fatos geradores (IN RFB 2.237/2024, art. 6º, na redação da IN RFB 2.248/2025).
- Pagamento: cada tributo vence na data própria. INSS e IRRF da folha vencem, em regra, no dia 20 do mês seguinte (antecipa para o dia útil anterior quando não há expediente bancário). Entregar a DCTFWeb no fim do mês não adia o pagamento.

## Saída

    CONFERÊNCIA DCTFWeb – [cliente] – PA [mm/aaaa]
    Débito | DCTFWeb | Origem (S-5011/R-9001/MIT) | Razão | Diferença
    INSS segurados | ____ | ____ | ____ | ____
    INSS patronal+RAT+terceiros | ____ | ____ | ____ | ____
    IRRF folha (0561 etc.) | ____ | ____ | ____ | ____
    Retenções Reinf | ____ | ____ | ____ | ____
    Tributos MIT | ____ | ____ | ____ | ____
    Créditos abatidos: família ____ maternidade ____ retenção 11% ____
    DARF: R$ ____  venc. __/__/____  Recibo DCTFWeb nº ____

## Erros comuns

- Deixar o eSocial ou a Reinf abertos e transmitir DCTFWeb sem os débitos.
- Corrigir valor direto na DCTFWeb em vez de corrigir a origem.
- Esquecer a retenção de 11% sofrida como crédito.
- Pagar o DARF da folha no último dia útil, junto com a entrega, e pagar multa.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
