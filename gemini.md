# gemini.md — Constituição do Projeto Prospector de Sites (Antigravity 2.0)

## 1. Visão Geral do Sistema
O **Prospector de Sites** é um ecossistema autônomo e determinístico para a plataforma Google Antigravity 2.0. Seu objetivo é automatizar o funil B2B comercial para agências e freelancers de desenvolvimento web:
`PROSPECTAR -> REDESENHAR (WORKFLOW ORQUESTRADO) -> PUBLICAR -> OFERTAR -> ACOMPANHAR -> CONTRATAR`

## 2. Invariantes Arquiteturais
1. **Ambiente Antigravity 2.0 Multi-MCP**:
   - Extração do Google Maps -> `Apify MCP` (Google Maps Scraper).
   - Validação de E-mails -> `Email Verification MCP`.
   - Avaliação Qualitativa Visual -> Subagente `/browser` rebaixado.
   - Extração de Copy/Conteúdo -> `Firecrawl MCP` (Markdown limpo).
   - Coleta de Assets Visuais -> `Playwright MCP` / Subagente `/browser`.
   - Auditoria de Qualidade -> `Lighthouse MCP`.
   - Deploy -> FTP direto / `Vercel MCP`.
   - Propostas e E-mails -> `Gmail MCP`.
   - Planilhas e CRM -> `Google Sheets MCP`.
   - Comandos Slash & Workflows (`.agents/workflows/studio-redesign.md` e `.agents/skills/[comando]/SKILL.md`).

2. **Segurança de Credenciais**:
   - A senha do cPanel/HostGator/FTP e chaves MCP **jamais** são solicitadas ou trafegadas no chat do agente.
   - Credenciais residem exclusivamente no arquivo de configuração local `prospector-config.json`.

3. **Checklist Anti-Spam (E-mail)**:
   - Apenas 1 link por proposta (apontando exclusivamente para a página-capa `proposta.html`).
   - Sem encurtadores de link ou palavras-gatilho promocionais.
   - Envio unitário (1 a 1) via Gmail MCP.

4. **Fidelidade do Redesign (Workflow Orquestrado)**:
   - Zero fatos ou depoimentos inventados.
   - Uso obrigatório da marca e fotos originais extraídas via Firecrawl e Playwright MCPs.

---

## 3. Schemas de Dados (Payloads de Entrada e Saída)

### A. Banco de Dados SQLite (`prospector.db`) — Tabela `leads`
| Campo | Tipo | Descrição |
|---|---|---|
| `slug` | TEXT PRIMARY KEY | Identificador único (ex: `clinica-sorriso`) |
| `nome` | TEXT | Nome do estabelecimento |
| `nicho` | TEXT | Nicho de atuação (ex: `dentista`, `advogado`) |
| `cidade` | TEXT | Cidade do estabelecimento |
| `nota` | REAL | Nota no Google Maps (>= 4.7) |
| `avaliacoes` | INTEGER | Número de avaliações (>= 40) |
| `email` | TEXT | E-mail público verificado (Email Verification MCP) |
| `telefone` | TEXT | Telefone formatado |
| `whatsapp` | TEXT | WhatsApp internacional (`55DDDnumero`) |
| `siteAntigo` | TEXT | URL do site original |
| `motivo` | TEXT | Defeito identificado no site atual |
| `status` | TEXT | `novo` \| `redesenhado` \| `publicado` \| `proposta` \| `respondeu` \| `fechado` \| `descartado` |
| `urlNova` | TEXT | URL de demonstração publicada |
| `dataProposta` | TEXT | Data de envio da proposta (YYYY-MM-DD) |
| `valor` | REAL | Valor total acordado (R$) |
| `obs` | TEXT | Observações / Resumos de conversas |
| `contratoStatus` | TEXT | `pendente` \| `enviado` \| `assinado` |
| `contratoEm` | TEXT | Data de emissão do contrato |
| `manutencao` | REAL | Mensalidade de manutenção (R$) |
| `pago` | INTEGER | `0` (não pago) ou `1` (pago) |
| `docCliente` | TEXT | CPF ou CNPJ do contratante |
| `endCliente` | TEXT | Endereço completo do contratante |
| `atualizado` | TEXT | Timestamp ISO da última atualização |

### B. Configuração Local (`prospector-config.json`)
```json
{
  "usuario": {
    "nome": "Seu Nome",
    "email": "seu-email@gmail.com",
    "whatsapp": "5511999999999",
    "cpf_cnpj": "000.000.000-00",
    "endereco": "Endereço Completo",
    "chave_pix": "sua-chave-pix"
  },
  "preferencias": {
    "nichos": ["dentista", "estetica", "advogado", "clinica"],
    "cidadePadrao": "São Paulo",
    "leadsPorBusca": 10,
    "modoEnvio": "rascunho"
  },
  "mcps": {
    "apify_token": "",
    "vercel_token": "",
    "firecrawl_api_key": ""
  },
  "host": {
    "tipo": "ftp",
    "servidor": "ftp.seudominio.com.br",
    "usuario": "usuario_ftp",
    "senha": "",
    "pastaRemota": "/public_html/projetos/",
    "urlBase": "https://seudominio.com.br/projetos/"
  }
}
```

---

## 4. Log de Manutenção e Regras de Evolução
- **Qualquer alteração na estrutura do SQLite ou MCPs** deve ser documentada neste arquivo.
- **Antes de qualquer codificação em `tools/`**, a conformidade com este documento é obrigatória.
