---
name: respostas
description: Verifica no Gmail quem respondeu
disable-model-invocation: true
---

# /respostas

1. Leia leads com status `proposta`.
2. Use a tool `search_threads` do MCP Gmail buscando mensagens do e-mail do lead após a data da proposta.
3. Se houver resposta: mude status para `respondeu` e adicione resumo em `obs`.
4. Dispare Hook `on-respostas-complete`. Sugira registrar em `/schedule`.
