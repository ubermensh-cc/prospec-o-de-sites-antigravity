# AGENTS.md — Instruções Permanentes do Prospector de Sites (Antigravity)

## Visão Geral do Sistema
Este workspace é a sede do **Prospector de Sites** (versão Google Antigravity). O sistema automatiza o ciclo comercial B2B para desenvolvimento de sites para negócios locais:
`PROSPECTAR -> REDESENHAR -> PUBLICAR -> OFERTAR -> ACOMPANHAR -> CONTRATAR`

---

## Primitivos do Antigravity Utilizados
- **Subagente `/browser`**: Responsável por pesquisas e coletas no Google Maps e raspagem de imagens/logos dos sites antigos dos clientes.
- **MCP Servers**:
  - `MCP Gmail`: Para criação de rascunhos (`create_draft`) e leitura de caixa de entrada (`search_threads`).
  - `MCP Google Sheets`: Para geração e atualização da planilha de prospecção.
- **Slash Commands**: Definidos em `.agents/skills/` com `disable-model-invocation: true`.
- **Dashboard & CRM Local**: SQLite (`prospector.db`) + `dashboard.html` + `dashboard-server.py`.
- **Deploy Multimodal**: FTP/SSH direto -> Task Assíncrona Nativa -> Subagente `/browser`.

---

## Matriz de Comandos Slash (Acionados pelo Usuário)
| Comando | Descrição | Skill Chamada |
|---|---|---|
| `/setup` | Configura o ambiente, credenciais locais e MCPs | `setup` |
| `/prospectar` | Varre o Google Maps e gera a planilha de leads | `prospectar` -> `prospeccao-maps` |
| `/redesenhar` | Cria landing page premium + editor visual + comparador | `redesenhar` -> `redesign-premium` |
| `/editor` | Abre o editor visual inline de um site | `editor` |
| `/publicar` | Publica as páginas e a proposta.html na hospedagem | `publicar` -> `deploy-hospedagem` |
| `/proposta` | Redige e gera rascunho da proposta comercial no Gmail | `proposta` -> `proposta-email` |
| `/respostas` | Checa no Gmail quem respondeu às propostas | `respostas` |
| `/followup` | Envia cobrança gentil para propostas paradas há 3+ dias | `followup` |
| `/contrato` | Emite minuta HTML e contrato Word (.docx) travado | `contrato` -> `contrato-servico` |

---

## Regras de Execução Invioláveis
1. **Segurança de Credenciais**: A senha de FTP/Hospedagem nunca deve ser exibida ou pedida no chat. Ela fica em `prospector-config.json`.
2. **Zero Fato Inventado**: No redesign, dados, marcas, fotos e depoimentos devem ser 100% reais, extraídos da empresa.
3. **Checklist Anti-Spam**: No e-mail de proposta, permitir APENAS 1 link (o da proposta.html), zero preços, zero palavras promocionais e envio 1 a 1 via Gmail.
4. **Atualização Reativa do CRM**: Cada comando que altera o estado do lead deve atualizar imediatamente o SQLite (`prospector.db`) e o `dashboard.html`.
