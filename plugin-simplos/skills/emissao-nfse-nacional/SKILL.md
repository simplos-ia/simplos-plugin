---
name: emissao-nfse-nacional
description: "Use quando precisar emitir uma NFS-e no Emissor Nacional (web, app ou API) com conferência de prestador, tomador, código de tributação nacional e municipal, local de incidência do ISS, alíquota, retenções federais e de ISS, regime do Simples e grupo IBS/CBS, e para cancelar ou substituir quando necessário."
metadata:
  categoria: "Notas Fiscais e Documentos Fiscais"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# Emissão de NFS-e no Emissor Nacional

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill Emissão de NFS-e no Emissor Nacional" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Cliente MEI ou empresa cujo município usa o Emissor Nacional precisa emitir nota de serviço.
- Revisão das primeiras notas de um cliente novo, antes de liberar a emissão para ele.

## Entradas necessárias

1. Prestador: CNPJ, inscrição municipal (se houver), regime (MEI, Simples, presumido, real) e situação no Simples.
2. Tomador: CPF ou CNPJ, nome, endereço (ou dados de estrangeiro), e-mail.
3. Serviço: descrição clara, código de tributação nacional (lista da LC 116/2003 detalhada no padrão nacional), código de tributação municipal quando o município exige, NBS quando pedido.
4. Local da prestação e município de incidência do ISS (regra geral: estabelecimento do prestador; exceções do art. 3º da LC 116/2003, como construção civil, limpeza e vigilância, vão para o local da execução).
5. Valor do serviço, deduções permitidas e descontos (incondicionado reduz a base; condicionado não).
6. Retenções: ISS retido pelo tomador (conforme lei municipal), IRRF, PIS, COFINS e CSLL (retenções federais quando aplicáveis), INSS (cessão de mão de obra/empreitada).
7. Competência (data da prestação).

## Passo a passo (emissor web)

1. Entre em nfse.gov.br/EmissorNacional com gov.br ou certificado do prestador.
2. Na primeira vez, confira os dados cadastrais e os parâmetros do município (alíquota, regimes especiais).
3. Emitir NFS-e (emissão completa, para não depender de modelos antigos):
   - Pessoas: confira prestador e preencha tomador.
   - Serviço: escolha o código de tributação nacional, município de incidência, descrição.
   - Valores: valor do serviço, descontos, deduções; tributação do ISS (tributável, imune, exportação, não incidência), alíquota (Simples informa a alíquota que vai na nota conforme a regra do Simples), retenção do ISS sim ou não.
   - Tributação federal: retenções de IRRF, CSRF e INSS quando houver; para Simples, informe a opção.
   - Grupo IBS/CBS: preencha conforme o leiaute vigente e as orientações para 2026.
4. Revise a pré-visualização (DPS) e emita. Baixe XML e DANFSe e envie ao tomador.
5. Lance no controle de faturamento do cliente com a chave da nota.

## Cancelamento e substituição

- Cancelar: evento de cancelamento no emissor, com justificativa, dentro do prazo do município. Nota com retenção já recolhida pelo tomador: alinhe com ele antes.
- Substituir: emitir NFS-e substituta referenciando a original, para corrigir dados sem perder o histórico.

## Validações antes de concluir

- [ ] Código de tributação compatível com a atividade e com o CNAE.
- [ ] Município de incidência correto (exceções do art. 3º da LC 116/2003).
- [ ] Retenções de ISS e federais coerentes com contrato e lei.
- [ ] Valor líquido = valor − retenções; tomador sabe o que reter.
- [ ] XML e DANFSe salvos.

## Saída

    NFS-e emitida – [prestador]
    Nº ____ Chave ____ Competência __/____
    Tomador: ____  Serviço (cód. nac.): ____  Município incidência: ____
    Valor R$ ____ | ISS __% R$ ____ (retido: sim/não) | IRRF R$ ____ | CSRF R$ ____ | INSS R$ ____
    Líquido: R$ ____

## Erros comuns

- Município de incidência errado em serviços do art. 3º da LC 116/2003.
- Marcar ISS retido sem previsão na lei municipal.
- Desconto condicionado abatido da base.
- Emitir pelo modelo salvo sem conferir os dados do tomador.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
