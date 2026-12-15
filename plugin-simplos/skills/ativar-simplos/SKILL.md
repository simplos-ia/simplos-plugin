---
name: ativar-simplos
description: "Use quando o usuário quiser liberar o pacote completo do Plugin Simplös (138 skills de contabilidade) ou perguntar como comprar, ativar, atualizar ou reinstalar as skills pagas: pede a chave de licença comprada na Kiwify, valida, baixa o pacote oficial, confere a integridade e instala as skills na pasta certa do agente."
metadata:
  categoria: "Ativação"
  tipo: "gratuita"
  versao: "2.0"
  autor: "Simplös"
  idioma: "pt-BR"
license: "Gratuita. Uso profissional permitido. Proibida a revenda."
---

# Ativar o Plugin Simplös completo

Este plugin gratuito traz 10 skills. O pacote completo tem 138 skills de contabilidade (apuração, SPED, folha e eSocial, fechamento, IRPF, societário, fiscalização, reforma tributária, notas fiscais, gestão do escritório e portais do governo) e é liberado com uma chave de licença individual.

## Quando usar

- O usuário pede uma skill que não está nas 10 gratuitas.
- O usuário diz que comprou o Plugin Simplös e quer ativar.
- O usuário quer atualizar ou reinstalar o pacote completo.

## Passo a passo

1. Pergunte se o usuário já tem a chave de licença (formato SIMP-XXXX-XXXX-XXXX, enviada depois da compra).
   - Não tem: mostre o link de compra que está em licenca.json (campo checkout_url) e explique que a chave chega por e-mail e na área de membros depois da compra. Não invente outro link.
2. Descubra a pasta de skills do agente:
   - Claude Code: ~/.claude/skills (usuário) ou .claude/skills (projeto).
   - Cursor: ~/.cursor/skills ou .cursor/skills.
   - Codex: ~/.codex/skills.
   - Outros agentes: pergunte qual é a pasta de skills.
   - Grok Bot e agentes que guardam skills por conta própria: baixe o pacote e salve cada skill como skill própria.
3. Rode o script, se o agente puder executar comandos:

       python3 scripts/ativar.py --chave SIMP-XXXX-XXXX-XXXX --destino <pasta de skills>

   Se o servidor de licenças ainda não estiver configurado (endpoint "A_DEFINIR"), use o arquivo baixado da área de membros:

       python3 scripts/ativar.py --zip <caminho do plugin-simplos-v2.zip> --destino <pasta de skills>

4. O script confere a integridade do arquivo (SHA-256), extrai só as pastas skills/<nome>/ e informa quantas skills foram instaladas. Não sobrescreve skills que não são do Simplös.
5. Peça para reiniciar o agente ou recarregar os plugins e teste com um pedido real (por exemplo, "Siga a skill apuracao-lucro-presumido").

## Segurança

- A chave é pessoal. Não a publique em repositório, print ou conversa compartilhada.
- Nunca peça senha da Kiwify, do e-mail ou de portais do governo para ativar.
- Baixe o pacote só do endereço devolvido pelo servidor de licenças do Simplös ou da área de membros.

## Erros comuns

- "Chave inválida": confira se foi copiada inteira, sem espaços.
- "Limite de ativações": a licença aceita um número limitado de instalações; peça a liberação pelo suporte da área de membros.
- Skills não aparecem: a pasta de destino está errada ou o agente não foi reiniciado.

---
© 2026 Simplös Tecnologia
