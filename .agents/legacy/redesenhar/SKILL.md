---
name: redesenhar
description: Redesenha sites em lote (mínimo 5)
argument-hint: "[URLs ou nomes]"
disable-model-invocation: true
---

# /redesenhar

1. Selecione os leads via argumento ou pegue os melhores com status `novo`.
2. Para cada cliente, execute a skill `redesign-premium` (use o /browser para puxar assets).
3. Gere página, editor e atualize o `comparar.html` (Obrigatório).
4. Dispare o Hook `on-redesenhar-complete` e altere o status para `redesenhado`.
5. Mostre o card `comparar.html`, depois as páginas/editores.
