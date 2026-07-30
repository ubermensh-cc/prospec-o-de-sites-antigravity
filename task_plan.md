# task_plan.md — Plano de Tarefas e Fases do Projeto (V.L.A.E.G.)

## Visão Geral do Plano
Reconstrução completa do plugin **Prospector de Sites** para o ecossistema Google Antigravity 2.0, utilizando primitivos nativos (subagentes `/browser`, MCP Servers, Slash Commands, Hooks e Tasks Assíncronas).

---

## Blueprint de Fases

### 🟢 Fase 0: Inicialização e Protocolo VLAEG (CONCLUÍDO)
- [x] Leitura de insumos (`prospector-antigravity-roadmap.txt`, `todas-skills-antigravity.md`, `Análise Técnica de Plugin Robusto.pdf`, `/protocolo-vlaeg`).
- [x] Inicialização da memória do projeto (`gemini.md`, `task_plan.md`, `findings.md`, `progress.md`).
- [x] Confirmação das 5 Perguntas de Descoberta pelo usuário.

### 🟢 Fase 1: Fundação do Sistema (Agents & Skills) (CONCLUÍDO)
- [x] Criar arquivo mestre `.agents/AGENTS.md` e `agents.md` com regras permanentes.
- [x] Estruturar a pasta `.agents/skills/` com as 15 Skills (6 Core + 9 Slash Commands).
- [x] Refletir regras invioláveis no `gemini.md` e `.agents/AGENTS.md`.

### 🟢 Fase 2: Gestão de Dados & Motores Determinísticos (CONCLUÍDO)
- [x] Implementar motor SQLite (`prospector.db`) e script [tools/init_db.py](file:///c:/Users/caval/OneDrive/Desktop/Nova%20pasta%20%282%29/tools/init_db.py) (Executado e verificado).
- [x] Implementar verificador de MCPs em [tools/verify_mcps.py](file:///c:/Users/caval/OneDrive/Desktop/Nova%20pasta%20%282%29/tools/verify_mcps.py).
- [x] Implementar o dashboard Kanban responsivo (`dashboard.html` + [tools/dashboard_server.py](file:///c:/Users/caval/OneDrive/Desktop/Nova%20pasta%20%282%29/tools/dashboard_server.py)).
- [x] Criar gerador de contratos DOCX em [tools/generate_docx.py](file:///c:/Users/caval/OneDrive/Desktop/Nova%20pasta%20%282%29/tools/generate_docx.py).
- [x] Elaborar POPs na Camada 1 (`architecture/pop-prospeccao.md`, `pop-redesign-deploy.md`, `pop-comercial-contrato.md`).

### ⚙️ Fase 3: Módulo de Prospecção Híbrida (Apify + Google Maps) (PRÓXIMA ETAPA)
- [x] Instalar e configurar o MCP da Apify no Antigravity.
- [x] Usar o MCP da Apify para extração massiva e estruturada (Google Maps Scraper).
- [x] Integrar filtros de nota (>= 4.7), avaliações (>= 40), site próprio e e-mail público.
- [x] Salvar os leads no SQLite (`prospector.db`) e sincronizar com Google Sheets.
- [x] Atualizar o comando `/prospectar` para usar o MCP da Apify.

### 🎨 Fase 4: Módulo de Redesign & Deploy
- [ ] Coleta de assets reais e copywriting PAS para o redesign.
- [ ] Desenvolver gerador de `[slug].html`, `[slug]-editor.html` e atualização autônoma do `comparar.html`.
- [ ] Implementar motor de deploy multimodal (FTP/SSH direto -> Task Assíncrona -> Subagente `/browser`) com verificação HTTPS bloqueante.
- [ ] Testar os comandos `/redesenhar`, `/editor` e `/publicar`.

### 💼 Fase 5: Módulo Comercial (Propostas, Gmail & Follow-up)
- [ ] Implementar gerador de e-mails de proposta com checklist anti-spam bloqueante.
- [ ] Conectar MCP Gmail para criação de rascunhos e busca de respostas (`search_threads`).
- [ ] Configurar automação de follow-up (3+ dias) e agendamento nativo via `/schedule`.
- [ ] Testar os comandos `/proposta`, `/respostas` e `/followup`.

### 📝 Fase 6: Módulo de Fechamento & Formalização
- [ ] Executar emissão de minutas HTML e contratos `.docx` travados via `generate_docx.py`.
- [ ] Integrar anexo automático e rascunho de e-mail de formalização.
- [ ] Testar o comando `/contrato` e fluxo ponta-a-ponta em 1 lead real de teste.
