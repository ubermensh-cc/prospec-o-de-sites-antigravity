# POP — Redesign Premium e Deploy Multimodal

## 1. Objetivo
Definir a padronização técnica para criação da nova versão da landing page do cliente e sua publicação em ambiente de produção.

## 2. Regras Invioláveis do Redesign
- **Zero fatos inventados**: Todos os serviços, dados e depoimentos devem vir do cliente.
- **Marca e fotos reais**: Utilizar o logo original e imagens extraídas via subagente `/browser`.
- **Copywriting PAS**: Estruturar a página em Problema, Agitação, Solução com botões diretos para o WhatsApp real (`wa.me/55...`).
- **Arquivos OBRIGATÓRIOS por cliente**:
  1. `sites/[slug]/[slug].html` (Landing Page)
  2. `sites/[slug]/[slug]-editor.html` (Editor Visual Inline)
  3. Atualização de `comparar.html` (Antes x Depois)

## 3. Matriz de Deploy Multimodal
1. **Método 1 (FTP/SSH direto)**: Tentado via script local.
2. **Método 2 (Task Assíncrona Nativa)**: Execução em background no Antigravity 2.0.
3. **Método 3 (Fallback Visual via `/browser`)**: O subagente abre o painel do servidor (cPanel/hPanel) para upload. A senha NUNCA passa pelo chat.
4. **Validação Bloqueante**: A URL final deve responder via HTTPS antes de marcar o status como `publicado`.
