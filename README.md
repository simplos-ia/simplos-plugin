# Plugin Simplös

Skills de IA para contabilidade, em português do Brasil, para agentes que aceitam skills (Grok, Claude Code, Cursor, Codex e outros).

Este repositório é a versão gratuita: 10 skills completas e a skill **ativar-simplos**, que libera o pacote completo de 138 skills com uma chave de licença.

## Skills gratuitas

| Skill | Para que serve |
|---|---|
| portal-simples-nacional-pgdas-d | Declarar o PGDAS-D, gerar o DAS, consultar e entregar a DEFIS no Portal do Simples |
| pgdas-d-conferencia-de-receitas-e-retificacao | Conferir receita e segregação do PGDAS-D e retificar |
| fator-r-simples-nacional | Calcular o Fator R e decidir entre Anexo III e V |
| portal-ecac-navegacao-e-caixa-postal | e-CAC: procuração, Caixa Postal e Relatório de Situação Fiscal |
| dctfweb-mit-conferencia-de-debitos | Conferir DCTFWeb e MIT contra eSocial, Reinf e contabilidade |
| acrescimos-moratorios-tributos-federais | Multa e juros Selic de DARF em atraso |
| irrf-folha-reducao-lei-15270 | IRRF de 2026 com a redução da Lei 15.270/2025 |
| conciliacao-bancaria | Conciliação bancária mensal |
| emissao-nfse-nacional | Emitir NFS-e no Emissor Nacional |
| retencao-10-dividendos-acima-de-50-mil | Retenção de 10% sobre lucros acima de R$ 50 mil no mês |
| ativar-simplos | Ativar o pacote completo com a chave de licença |

## Pacote completo

138 skills: apuração de tributos, obrigações acessórias e SPED, folha e eSocial, escrituração e fechamento, análise e valuation, IRPF, societário, fiscalização e regularização, reforma tributária (CBS e IBS), notas fiscais, gestão do escritório, pesquisa de legislação e portais da Receita Federal e do governo. Cada skill traz quando usar, entradas, caminho no sistema oficial, passo a passo, validações, prazos, base legal, modelo de saída e erros comuns.

Licença individual por R$ 9,90. Depois da compra, peça ao seu agente: "ativar Simplös".

## Instalação

### Claude Code

    /plugin marketplace add <endereço deste repositório>
    /plugin install plugin-simplos@simplos

### Grok Build, Cursor e Codex

Instale pelo marketplace de plugins do agente (plugin-simplos) ou adicione este repositório como marketplace. O manifesto fica em .cursor-plugin/marketplace.json.

### Outros agentes

Copie as pastas de plugin-simplos/skills/ para a pasta de skills do agente.

## Aviso

As skills produzem rascunho de apoio. Valores, alíquotas, prazos e códigos mudam por ano, regime e município: confira na fonte oficial vigente. A conferência final é do contador responsável. Não inclua dados pessoais de clientes em IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
