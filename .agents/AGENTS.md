# AGENTS.md — Instruções Permanentes do Prospector de Sites (Antigravity 2.0)

## Visão Geral do Sistema
Este workspace é a sede do **Prospector de Sites** (versão Google Antigravity 2.0). O sistema automatiza o ciclo comercial B2B para desenvolvimento de sites para negócios locais:
`PROSPECTAR -> REDESENHAR (WORKFLOW ORQUESTRADO) -> PUBLICAR -> OFERTAR -> ACOMPANHAR -> CONTRATAR`

---

## Primitivos do Antigravity & MCP Servers Utilizados
- **Subagente `/browser`**: Avaliação de qualidade visual ("site ruim", "sem CTA") e captura complementar de assets.
- **MCP Servers**:
  - `Apify MCP`: Extração massiva e estruturada no Google Maps (Google Maps Scraper).
  - `Email Verification MCP`: Higienização e descarte automático de e-mails inválidos/catch-all antes do SQLite.
  - `Firecrawl MCP`: Extração de texto e estrutura limpa em Markdown do site original do cliente.
  - `Playwright MCP / /browser`: Coleta de assets visuais reais (imagens, logotipo original).
  - `Lighthouse MCP`: Auditoria de performance, acessibilidade e SEO da landing page gerada.
  - `Vercel MCP`: Deploy opcional ultrarrápido para links de demonstração.
  - `Gmail MCP`: Criação de rascunhos (`create_draft`) e leitura de caixa de entrada (`search_threads`).
  - `Google Sheets MCP`: Geração e atualização da planilha de prospecção.
- **Workflows Orquestrados**: `.agents/workflows/studio-redesign.md` para execução em pipeline de micro-skills.
- **Slash Commands**: Definidos em `.agents/skills/` com `disable-model-invocation: true`.
- **Dashboard & CRM Local**: SQLite (`prospector.db`) + `dashboard.html` + `dashboard-server.py`.

---

## Matriz de Comandos Slash e Workflows
| Comando / Workflow | Descrição | Componente Chamado |
|---|---|---|
| `/setup` | Configura o ambiente, credenciais locais e MCPs | `setup` |
| `/prospectar` | Extração via Apify MCP + Validação Email MCP + Filtro `/browser` | `prospectar` -> `Apify MCP` |
| `/studio-redesign` | Workflow orquestrado de redesign de alta qualidade | Encadeia 5 micro-skills (`extrair-site`, `coletar-assets`, `frontend-direction`, `gerar-html-premium`, `auditoria-site`) |
| `/editor` | Abre o editor visual inline de um site | `editor` |
| `/publicar` | Publica as páginas (FTP / Vercel MCP) | `publicar` -> `deploy-hospedagem` |
| `/proposta` | Redige e gera rascunho da proposta comercial no Gmail | `proposta` -> `proposta-email` |
| `/respostas` | Checa no Gmail quem respondeu às propostas comercialmente | `respostas` -> `Gmail MCP` |
| `/followup` | Envia cobrança gentil para propostas paradas há 3+ dias | `followup` |
| `/contrato` | Emite minuta HTML e contrato Word (.docx) travado | `contrato` -> `generate_docx.py` |

---

## Regras de Execução Invioláveis
1. **Segurança de Credenciais**: A senha de FTP/Hospedagem e Chaves MCP nunca devem ser exibidas ou pedidas no chat. Elas ficam em `prospector-config.json`.
2. **Zero Fato Inventado**: No redesign, dados, marcas, fotos e depoimentos devem ser 100% reais, extraídos da empresa via Firecrawl e Playwright MCPs.
3. **Checklist Anti-Spam**: No e-mail de proposta, permitir APENAS 1 link (o da proposta.html), zero preços, zero palavras promocionais e envio 1 a 1 via Gmail MCP.
4. **Higienização Rígida de Leads**: E-mails inválidos/catch-all identificados pelo Email Verification MCP devem classificar o lead como `descartado` imediatamente.
5. **Atualização Reativa do CRM**: Cada comando que altera o estado do lead deve atualizar imediatamente o SQLite (`prospector.db`) e o `dashboard.html`.
