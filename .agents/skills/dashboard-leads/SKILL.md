---
name: dashboard-leads
description: Atualizar o dashboard local de leads (SQLite + HTML) via hooks.
---

# Dashboard de leads (Antigravity)

1. A Fonte da Verdade é o `prospector.db` (SQLite).
2. Schema básico: `slug, nome, nicho, cidade, nota, avaliacoes, email, telefone, whatsapp, siteAntigo, motivo, status, urlNova, dataProposta, valor, obs, contratoStatus, contratoEm, manutencao, pago, atualizado`.
3. Gere e atualize o `dashboard.html` injetando os dados JSON.
4. Mapeie os status corretos: novo -> redesenhado -> publicado -> proposta -> respondeu -> fechado / descartado.
