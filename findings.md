# findings.md — Pesquisas, Descobertas e Restrições Técnicas

## 1. Mapeamento Arquitetural: Claude Cowork vs. Google Antigravity

| Recurso | Claude Cowork (Original) | Google Antigravity (Versão 2.0) | Benefício / Impacto |
|---|---|---|---|
| **Navegação Web / Scraping** | Claude in Chrome | Subagente dedicado `/browser` | Economia maciça de janela de contexto do agente principal. |
| **Comandos do Usuário** | Plugin Slash Commands (`/commands`) | Antigravity Skills (`.agents/skills/`) com `disable-model-invocation: true` | Previne execução acidental; execução sob demanda estrita. |
| **Integração de E-mail/Planilha** | Conectores Nativos do Claude | MCP Servers (`Gmail`, `Google Sheets`) | Padronização via protocolo aberto Model Context Protocol (MCP). |
| **Deploy de Páginas** | Fila `fila-publicacao.txt` + `schtasks`/`launchd` | Task Assíncrona Nativa + script FTP/SSH + Fallback via `/browser` | Dispensa criação de rotinas no Windows/Mac; gestão nativa em background. |
| **Checagens Diárias** | Rotina manual no chat | `/schedule` (Timer/Cron nativo) | Automação passiva de verificações de inbox e follow-ups. |
| **Instruções Mestre** | `CLAUDE.md` | `agents.md` na raiz do Project | Centralização de regras, personas e conectores MCP. |

## 2. Restrições e Pontos de Atenção
1. **Registro Manual de MCPs**:
   - Os servidores MCP para Gmail e Sheets precisam estar declarados no `agents.md` e configurados no ambiente local do usuário.
2. **Segurança de Credenciais de Hospedagem**:
   - A senha do FTP/cPanel nunca deve ser exibida ou solicitada no chat. O arquivo `prospector-config.json` armazena dados locais, ou o usuário loga manualmente quando o subagente `/browser` for acionado como fallback.
3. **Filtro Anti-Spam de E-mail**:
   - Limite estrito de 1 link (página-capa), sem encurtadores, sem termos de venda e envios 1 a 1 via Gmail pessoal.
