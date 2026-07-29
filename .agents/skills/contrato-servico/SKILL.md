---
name: contrato-servico
description: Gerar contrato de prestação de serviço em HTML e DOCX travado.
---

# Contrato de prestação de serviço (Antigravity)

1. Colete os dados das fontes: Banco (nome, cidade, valor, URL) -> Config (dados do prestador) -> Usuário (CPF/CNPJ, forma de pagamento).
2. Gere o HTML (`sites/[slug]/contrato-[slug].html`).
3. Gere o DOCX usando `python-docx` com proteção `readOnly` e regiões editáveis para os campos que o cliente preencher.
4. Crie um rascunho de e-mail via MCP Gmail, anexando o contrato.
5. Regra: Nunca remova o aviso de "minuta base" e nunca invente cláusulas financeiras.
