---
name: portal-ecac-navegacao-e-caixa-postal
description: "Use quando precisar operar o e-CAC da Receita Federal pelo escritório: entrar com gov.br ou certificado, trocar o perfil para o CNPJ do cliente com procuração, ler a Caixa Postal (intimações, termos e avisos), emitir o Relatório de Situação Fiscal, ver pendências que impedem a certidão, consultar pagamentos e cadastrar procurações."
metadata:
  categoria: "Portais da Receita Federal e do Governo"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# e-CAC: navegação, caixa postal e situação fiscal

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill e-CAC: navegação, caixa postal e situação fiscal" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Rotina semanal ou mensal de conferência dos clientes (caixa postal e pendências).
- Antes de pedir certidão negativa (CND) ou de uma licitação, financiamento ou venda.
- Quando chega aviso de malha, intimação ou termo de exclusão.

## Entradas necessárias

1. Acesso: conta gov.br (prata ou ouro) do contador ou do responsável legal, ou certificado digital.
2. Procuração eletrônica do cliente ao contador (ou ao escritório) cadastrada no e-CAC com os serviços necessários.
3. Lista dos CNPJs e CPFs da carteira.

## Passo a passo

### 1. Acesso e perfil

1. Entre em cav.receita.fazenda.gov.br com gov.br ou certificado.
2. Para agir pelo cliente, clique em Alterar perfil de acesso e escolha procurador, informando o CNPJ ou CPF do outorgante. O sistema só mostra os serviços que a procuração cobre.
3. Procuração: o cliente (com certificado ou gov.br ouro) cadastra em Senhas e Procurações > Procuração eletrônica, escolhendo os serviços e a validade. Sem acesso, existe a solicitação presencial ou por processo digital com o formulário de procuração da Receita.

### 2. Caixa Postal

1. No topo do e-CAC, abra a Caixa Postal. Mensagens importantes (intimações, termos de exclusão, avisos de cobrança) ficam marcadas.
2. Abrir a mensagem pode dar ciência: o prazo de resposta começa na ciência, ou automaticamente depois de 15 dias da entrega no domicílio tributário eletrônico (Decreto 70.235/1972, art. 23). Por isso leia toda semana.
3. Para cada mensagem, registre: data, assunto, prazo e responsável, e salve o PDF.

### 3. Situação fiscal

1. Certidões e Situação Fiscal > Consulta Pendências - Situação Fiscal > Relatório de Situação Fiscal. Gere o PDF.
2. O relatório lista: débitos em aberto (DCTFWeb, PGDAS-D, parcelamentos), omissões de declaração (falta de DCTFWeb, ECF, EFD, DEFIS etc.), pendências na PGFN e no cadastro.
3. Para cada item, decida: pagar, parcelar, entregar a declaração omitida, retificar declaração errada ou pedir revisão (quando já pago ou com suspensão).
4. Sem pendências, emita a certidão em Certidões e Situação Fiscal ou no site da Receita (certidão conjunta RFB/PGFN).

### 4. Consultas úteis

- Pagamentos e Parcelamentos: comprovantes de DARF e parcelamentos ativos.
- Declarações e Demonstrativos: DCTFWeb, PER/DCOMP, consulta de declarações entregues.
- Processos digitais (e-Processo): juntada de documentos em resposta a intimações.

## Validações antes de concluir

- [ ] Perfil correto (CNPJ do cliente, não o do escritório).
- [ ] Todas as mensagens novas registradas com prazo.
- [ ] Relatório de Situação Fiscal salvo com data.
- [ ] Plano de ação para cada pendência.

## Saída

    e-CAC – [cliente] – [data]
    Caixa Postal: __ novas | Prazo mais próximo: __/__/____ (assunto ____)
    Situação fiscal: sem pendências | pendências:
    - Débito ____ PA ____ R$ ____ -> ação ____
    - Omissão ____ -> ação ____
    Certidão: emitida (validade __/__/____) | impedida

## Erros comuns

- Achar que não abrir a Caixa Postal evita a ciência (ela ocorre por decurso de prazo).
- Esquecer de trocar o perfil e consultar o CNPJ errado.
- Procuração vencida ou sem o serviço necessário.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
