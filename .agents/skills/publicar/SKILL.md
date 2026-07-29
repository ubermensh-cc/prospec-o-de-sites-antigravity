---
name: publicar
description: Sobe páginas e retorna URLs
argument-hint: "[nome ou todos]"
disable-model-invocation: true
---

# /publicar

1. Leia as credenciais em `prospector-config.json`.
2. Execute a skill `deploy-hospedagem`. Gere primeiro a página-capa `proposta.html`.
3. Verifique HTTPS (bloqueante).
4. Dispare Hook `on-publicar-complete`. Status vira `publicado`.
