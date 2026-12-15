---
name: fator-r-simples-nacional
description: "Use quando precisar calcular mês a mês o Fator R (folha de salários dos 12 meses anteriores ÷ receita bruta dos 12 meses anteriores) das atividades de serviço que ficam no Anexo III com Fator R igual ou acima de 28% e no Anexo V abaixo disso, conferir o que entra na folha, informar no PGDAS-D e planejar o pró-labore com segurança."
metadata:
  categoria: "Apuração de Tributos"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# Fator R no Simples Nacional

> **Aviso.** Rascunho de apoio para o contador. Valores, alíquotas, prazos e códigos mudam por ano, regime, estado e município. Confira na fonte oficial vigente antes de transmitir, pagar ou orientar o cliente. A conferência final é do contador responsável.

## Como usar com qualquer IA

Cole este arquivo na conversa com o seu agente (Grok, Claude, ChatGPT, Gemini ou outro), escreva "Siga a skill Fator R no Simples Nacional" e envie as entradas listadas abaixo. Revise a saída com a lista de validações antes de usar.

## Quando usar

- Todo mês, no PGDAS-D de prestadores de serviço cujas atividades estão sujeitas ao Fator R (as do art. 18, § 5º-I, da LC 123/2006, por exemplo serviços de engenharia, arquitetura, medicina, odontologia, fisioterapia, publicidade, auditoria, consultoria, programação e outros listados no anexo VI da Resolução CGSN 140/2018).
- No planejamento: quanto de pró-labore ou folha o cliente precisa para ficar no Anexo III.
- Ao abrir empresa de serviço e escolher a atividade (CNAE).

## Entradas necessárias

1. Receita bruta de cada um dos 12 meses anteriores ao PA (RBT12), mercado interno e externo.
2. Folha de salários de cada um dos 12 meses anteriores ao PA, com: salários e remunerações pagas a empregados, pró-labore dos sócios, 13º salário, férias, contribuição patronal previdenciária (CPP/INSS patronal, quando houver) e FGTS recolhido.
3. Atividades e CNAEs da empresa, para confirmar que estão sujeitas ao Fator R.
4. Data de início de atividade, se a empresa tem menos de 13 meses.

## Regra

- Fator R = folha de salários dos 12 meses anteriores ÷ receita bruta dos 12 meses anteriores.
- Fator R igual ou maior que 0,28: tributa no Anexo III. Menor que 0,28: tributa no Anexo V (LC 123/2006, art. 18, §§ 5º-J e 5º-M).
- Folha de salários, para este fim, é o total pago nos 12 meses anteriores como remuneração a pessoas físicas decorrente do trabalho, incluído o pró-labore, mais a contribuição patronal previdenciária e o FGTS efetivamente recolhidos (LC 123/2006, art. 18, § 24). Não entram aluguéis nem distribuição de lucros.
- Os valores da folha devem estar informados no eSocial (e no FGTS Digital) para serem considerados.
- Empresa em início de atividade: a Resolução CGSN 140/2018 traz a regra de proporcionalização para os primeiros meses. Aplique a regra da resolução, não uma média estimada.

## Passo a passo

1. Liste os 12 meses anteriores ao PA (para o PA de março, use março do ano anterior a fevereiro do ano atual).
2. Some a receita bruta dos 12 meses (deve bater com a RBT12 do PGDAS-D).
3. Some a folha dos 12 meses por componente (salários, pró-labore, 13º, férias, CPP, FGTS), com base nos totalizadores do eSocial e nas guias pagas.
4. Divida e arredonde só no fim. Compare com 0,28.
5. No PGDAS-D, informe a folha de salários pedida pelo sistema; ele calcula o Fator R e escolhe o anexo. Confira se o sistema chegou ao mesmo anexo que você.
6. Projete os próximos 3 meses: se o Fator R está perto de 28%, simule quanto de pró-labore adicional mantém o Anexo III e compare o custo (INSS do sócio, IRRF e, se houver, encargos) com a economia de DAS.

## Exemplo para conferir a lógica

Receita dos 12 meses: R$ 600.000. Folha dos 12 meses (pró-labore + salários + FGTS): R$ 150.000. Fator R = 0,25: Anexo V. Para chegar a 0,28 são necessários R$ 168.000 de folha nos 12 meses, ou seja, R$ 18.000 a mais distribuídos nos meses seguintes. Compare esse custo com a diferença entre as alíquotas efetivas dos anexos V e III para a mesma RBT12.

## Validações antes de concluir

- [ ] Atividade realmente sujeita ao Fator R (confira no anexo VI da Resolução CGSN 140/2018).
- [ ] Folha usada = eSocial e guias pagas (nada informado só na planilha).
- [ ] Distribuição de lucros fora da folha.
- [ ] Anexo apurado = anexo aplicado pelo PGDAS-D.
- [ ] Pró-labore de planejamento é compatível com o trabalho real do sócio e foi lançado e recolhido.

## Prazos

O Fator R é apurado a cada PA, no PGDAS-D do mês (até o dia 20 do mês seguinte). A folha que conta é a informada no eSocial nos prazos próprios.

## Saída

    FATOR R – [cliente] – PA [mm/aaaa]
    Receita 12 meses: R$ ____
    Folha 12 meses: salários R$ ____ + pró-labore R$ ____ + 13º/férias R$ ____ + CPP R$ ____ + FGTS R$ ____ = R$ ____
    Fator R: ____ %  ->  Anexo III | Anexo V
    Folha que falta para 28%: R$ ____
    Recomendação: ____

## Erros comuns

- Contar distribuição de lucros como folha.
- Usar pró-labore lançado na contabilidade mas não informado no eSocial.
- Usar a receita do próprio PA em vez dos 12 meses anteriores.
- Criar pró-labore artificial sem recolher INSS e IRRF: o planejamento cai na fiscalização.

---
Material de apoio para contadores. Não substitui o julgamento do contador responsável. Não inclua dados pessoais de clientes em conversas com IAs públicas sem base legal (LGPD).

© 2026 Simplös Tecnologia
