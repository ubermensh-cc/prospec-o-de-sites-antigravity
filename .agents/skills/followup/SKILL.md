---
name: followup
description: Gera follow-up para propostas paradas (3+ dias)
disable-model-invocation: true
---

# /followup

1. Rode lógica de `/respostas` para não cobrar quem já respondeu.
2. Selecione leads com `proposta` há 3+ dias sem followup anterior.
3. Gere e-mail curto (máx 4 linhas) via MCP Gmail (rascunho).
4. Dispare Hook `on-followup-complete`.
