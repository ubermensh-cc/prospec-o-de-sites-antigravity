# POP — Prospecção e Qualificação no Google Maps

## 1. Objetivo
Definir o procedimento operacional padrão para identificação e qualificação determinística de leads B2B no Google Maps.

## 2. Ferramentas Utilizadas
- Subagente nativo `/browser`
- Banco SQLite (`prospector.db`) via `tools/init_db.py`
- MCP Server `Google Sheets`
- Tabela local `leads.md`

## 3. Critérios de Seleção (Filtros Bloqueantes)
1. **Filtro 1**: Nota no Google Maps >= 4.7 e Número de Avaliações >= 40.
2. **Filtro 2**: O estabelecimento DEVE possuir um site próprio ativo (redes sociais ou diretórios de terceiros não qualificam).
3. **Filtro 3 (Qualidade do Site)**: O site atual deve apresentar 2 ou mais dos seguintes defeitos:
   - Layout datado/sem estética moderna
   - Ausência de chamadas para ação (CTAs) claras
   - Domínio gratuito/subdomínio
   - Ausência de responsividade mobile
   - Conteúdo desorganizado ou sem prova social
4. **Filtro 4**: Presença de **E-mail público obrigatório**.

## 4. Fluxo de Execução
1. Ler preferências de `prospector-config.json`.
2. Disparar subagente `/browser` para navegar no Maps (`[nicho] em [cidade]`).
3. Para cada estabelecimento qualificado:
   - Extrair Nome, Cidade, Telefone, WhatsApp (`55DDDnumero`), E-mail, Site Antigo e Motivo.
   - Registrar no `prospector.db` (status `novo`).
   - Sincronizar planilha Google Sheets.
4. Executar Hook `on-prospectar-complete` para atualizar `dashboard.html`.
