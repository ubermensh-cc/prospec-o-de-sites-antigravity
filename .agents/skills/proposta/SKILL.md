---
name: proposta
description: Escreve rascunho de e-mail via Gmail
argument-hint: "[nome ou todos]"
disable-model-invocation: true
---

# /proposta

1. Leia leads com status `publicado`.
2. Execute a skill `proposta-email`, aplicando o checklist anti-spam de forma estrita.
3. Crie o rascunho via MCP Gmail.
4. Dispare Hook `on-proposta-complete` (atualize status e data).
