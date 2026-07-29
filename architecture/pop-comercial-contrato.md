# POP — Comercial, Propostas, Gmail e Contratos

## 1. Objetivo
Estruturar o envio de propostas comerciais de alta conversão, checagem autônoma de respostas e emissão de contratos jurídicos travados.

## 2. Checklist Anti-Spam (E-mail de Proposta)
- **Apenas 1 link**: Apontando exclusivamente para a página-capa `proposta.html`.
- **Zero preços e termos de venda**: Sem palavras-gatilho ("oferta", "desconto", "grátis").
- **Assunto em formato de dúvida**: <= 60 caracteres (ex: "Dúvida sobre o site da Clínica Sorriso").
- **Envio 1 a 1 via MCP Gmail**: Rascunho montado via `create_draft`.

## 3. Gestão de Respostas e Follow-up
- Leitura de inbox via MCP Gmail (`search_threads`).
- Se o lead não responder após 3 dias úteis: Gerar rascunho de follow-up curto (máximo 4 linhas).

## 4. Emissão de Contratos
- Gerado via `tools/generate_docx.py`.
- Formato `.docx` com proteção `readOnly` e marcação amarela apenas nos campos onde o cliente deve preencher (CPF/CNPJ, Endereço, Data e Assinatura).
