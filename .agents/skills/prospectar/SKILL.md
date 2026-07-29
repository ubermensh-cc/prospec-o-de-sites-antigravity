---
name: prospectar
description: Busca leads no Maps e gera planilha
argument-hint: "[nicho] [cidade]"
disable-model-invocation: true
---

# /prospectar

1. Leia `prospector-config.json` e `leads.md`. Exclua profissionais já mapeados.
2. Defina nicho e cidade (via argumentos ou config).
3. Execute a skill `prospeccao-maps`.
4. Dispare o Hook `on-prospectar-complete` para atualizar o `dashboard-leads`.
5. Confirme: "Dashboard atualizado: [N] leads".
