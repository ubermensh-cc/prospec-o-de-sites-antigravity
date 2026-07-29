# PROSPECTOR DE SITES — VERSÃO ANTIGRAVITY (SKILLS COMPLETAS)
Este documento contém todas as 15 skills (6 skills core de negócio + 9 skills de comandos slash) necessárias para rodar o ecossistema completo no Google Antigravity.

Crie a estrutura de pastas `.agents/skills/` na raiz do seu Project e salve o conteúdo de cada bloco abaixo no seu respectivo arquivo `SKILL.md`.

====================================================================
PARTE 1: SKILLS CORE (Lógica de Negócio e Hooks)
====================================================================

### 1. .agents/skills/prospeccao-maps/SKILL.md
```markdown
---
name: prospeccao-maps
description: Buscar negócios no Google Maps com sites ruins, qualificar leads e montar a planilha.
---

# Prospecção no Google Maps (Antigravity)

1. Dispare um subagente com `/browser` apontando para `https://www.google.com/maps`, buscando `[nicho] em [cidade]`.
2. Filtros obrigatórios por estabelecimento:
   - Filtro 1: nota >= 4.7 e avaliações >= 40.
   - Filtro 2: Precisa ter site próprio ativo (diretório de terceiros não conta).
   - Filtro 3 (Site ruim - 2+ critérios): layout datado, sem CTA, domínio gratuito, não responsivo, conteúdo desorganizado, sem prova social.
   - E-mail público é OBRIGATÓRIO.
3. Pare ao atingir a meta do config ou 25 estabelecimentos avaliados.
4. Capture o WhatsApp sempre no formato 55DDDnumero.
5. Use a tool do MCP Google Sheets para atualizar a planilha "Leads Prospector — [nicho] [cidade]".
6. Atualize o arquivo local `leads.md`.
```

### 2. .agents/skills/redesign-premium/SKILL.md
```markdown
---
name: redesign-premium
description: Versão premium mantendo conteúdo, logo e fotos reais.
---

# Redesign premium (Antigravity)

1. Use o subagente `/browser` para abrir o site original. Role a página inteira para vencer lazy-load e capture as URLs reais das imagens (`img.currentSrc`) e do logo.
2. Escreva `sites/[slug]/[slug].html` com CSS inline. A estrutura deve conter: hero, prova social, serviços, sobre, localização e rodapé.
3. Regras Invioláveis: Zero fato inventado. Fotos e logos originais OBRIGATÓRIOS. Identidade preservada. Responsividade total (360px a 1440px).
4. O copywriting deve usar técnica PAS (Problema, Agitação, Solução) e ter CTAs diretos para o WhatsApp real do cliente.
5. Gere o Artifact de screenshot (antes/depois).
6. Gere `sites/[slug]/[slug]-editor.html` injetando a camada de edição visual.
```

### 3. .agents/skills/deploy-hospedagem/SKILL.md
```markdown
---
name: deploy-hospedagem
description: Publicar páginas na hospedagem via script local, FTP ou painel.
---

# Deploy de páginas (Antigravity)

1. Leia as credenciais de `prospector-config.json` (bloco `host`). NUNCA exiba a senha no chat.
2. Tente os seguintes métodos em ordem:
   - Método 1 (Recomendado): FTP/SSH direto (`curl` ou `rsync`) via script Python ou task nativa do Antigravity.
   - Método 2: Task assíncrona executando em background.
   - Método 3: Subagente `/browser` acessando o painel web (cPanel/hPanel) - o agente navega e faz upload, sem ver a senha (usuário loga).
3. Verificação bloqueante: Abra a URL e confirme que carrega via HTTPS válido.
```

### 4. .agents/skills/proposta-email/SKILL.md
```markdown
---
name: proposta-email
description: Escrever e enviar a proposta comercial por e-mail via MCP Gmail.
---

# Proposta por e-mail (Antigravity)

1. Rapport: Inicie com elogio específico (nota/avaliação) e aponte um defeito do site de forma construtiva.
2. Checklist anti-spam (Bloqueante):
   - Apenas 1 link (a página-capa publicada).
   - Sem encurtadores. Link como âncora HTML limpa.
   - Domínio profissional (sem subdomínios temporários).
   - Sem palavras-gatilho (grátis, urgente, promoção).
   - Assunto <= 60 caracteres, em formato de pergunta.
3. Use o MCP Gmail (tool `create_draft`) para gerar o rascunho.
```

### 5. .agents/skills/dashboard-leads/SKILL.md
```markdown
---
name: dashboard-leads
description: Atualizar o dashboard local de leads (SQLite + HTML) via hooks.
---

# Dashboard de leads (Antigravity)

1. A Fonte da Verdade é o `prospector.db` (SQLite).
2. Schema básico: `slug, nome, nicho, cidade, nota, avaliacoes, email, telefone, whatsapp, siteAntigo, motivo, status, urlNova, dataProposta, valor, obs, contratoStatus, contratoEm, manutencao, pago, atualizado`.
3. Gere e atualize o `dashboard.html` injetando os dados JSON.
4. Mapeie os status corretos: novo -> redesenhado -> publicado -> proposta -> respondeu -> fechado.
```

### 6. .agents/skills/contrato-servico/SKILL.md
```markdown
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
```

====================================================================
PARTE 2: COMANDOS SLASH (Gatilhos do Usuário)
====================================================================

### 7. .agents/skills/setup/SKILL.md
```markdown
---
name: setup
description: Configura o ambiente do Prospector (roda uma vez)
disable-model-invocation: true
---

# /setup

1. Confirme que há uma pasta conectada ao Project.
2. Procure `prospector-config.json`. Se não houver, colete: assinatura, nichos padrão, cidade padrão.
3. Oriente o preenchimento dos dados de hospedagem DIRETAMENTE no json local. Não peça senha no chat.
4. Confirme que os MCP servers (Gmail e Sheets) estão no `agents.md`.
5. Salve o config, inicialize o banco (`dashboard-leads`) e teste a hospedagem (`deploy-hospedagem`).
```

### 8. .agents/skills/prospectar/SKILL.md
```markdown
---
name: prospectar
description: Busca leads no Maps e gera planilha
argument-hint: "[nicho] [cidade]"
disable-model-invocation: true
---

# /prospectar

1. Leia `prospector-config.json` e `leads.md`. Exclua profissionais já mapeados.
2. Defina nicho e cidade (via argumentos ou config).
3. Execute a skill `prospeccao-maps`.
4. Dispare o Hook `on-prospectar-complete` para atualizar o `dashboard-leads`.
5. Confirme: "Dashboard atualizado: [N] leads".
```

### 9. .agents/skills/redesenhar/SKILL.md
```markdown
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
```

### 10. .agents/skills/editor/SKILL.md
```markdown
---
name: editor
description: Abre editor visual de uma página
argument-hint: "[nome do cliente]"
disable-model-invocation: true
---

# /editor

1. Identifique a página e leia `sites/[slug]/[slug].html`.
2. Regenere o arquivo `[slug]-editor.html` com a camada de edição visual.
3. Explique ao usuário como usar e exportar.
```

### 11. .agents/skills/publicar/SKILL.md
```markdown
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
```

### 12. .agents/skills/proposta/SKILL.md
```markdown
---
name: proposta
description: Escreve rascunho de e-mail via Gmail
argument-hint: "[nome ou todos]"
disable-model-invocation: true
---

# /proposta

1. Leia leads com status `publicado`.
2. Execute a skill `proposta-email`, aplicando o checklist anti-spam de forma estrita.
3. Crie o rascunho via MCP Gmail.
4. Dispare Hook `on-proposta-complete` (atualize status e data).
```

### 13. .agents/skills/respostas/SKILL.md
```markdown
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
```

### 14. .agents/skills/followup/SKILL.md
```markdown
---
name: followup
description: Gera follow-up para propostas paradas (3+ dias)
disable-model-invocation: true
---

# /followup

1. Rode lógica de `/respostas` para não cobrar quem já respondeu.
2. Selecione leads com `proposta` há 3+ dias sem followup anterior.
3. Gere e-mail curto (máx 4 linhas) via MCP Gmail (rascunho).
4. Dispare Hook `on-followup-complete`.
```

### 15. .agents/skills/contrato/SKILL.md
```markdown
---
name: contrato
description: Gera minuta e DOCX travado do fechamento
argument-hint: "[nome]"
disable-model-invocation: true
---

# /contrato

1. Identifique o lead com status `fechado`/`respondeu`.
2. Colete os dados via banco ou usuário.
3. Execute `contrato-servico` (gera HTML e DOCX).
4. Gere rascunho via MCP Gmail com o DOCX.
5. Dispare Hook `on-contrato-complete` (status do contrato = enviado).
