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
