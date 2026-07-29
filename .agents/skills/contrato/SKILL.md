---
name: contrato
description: Gera minuta e DOCX travado do fechamento
argument-hint: "[nome]"
disable-model-invocation: true
---

# /contrato

1. Identifique o lead com status `fechado`/`respondeu`.
2. Colete os dados via banco ou usuário.
3. Execute `contrato-servico` (gera HTML e DOCX).
4. Gere rascunho via MCP Gmail com o DOCX.
5. Dispare Hook `on-contrato-complete` (status do contrato = enviado).
