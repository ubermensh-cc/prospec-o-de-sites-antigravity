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
6. Atualize o arquivo local `leads.md` e o SQLite `prospector.db`.
