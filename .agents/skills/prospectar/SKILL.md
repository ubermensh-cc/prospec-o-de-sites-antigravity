---
name: prospectar
description: Varre o Google Maps em busca de leads, usando filtros determinísticos (nota >= 4.7, 40+ avaliações) via Apify.
disable-model-invocation: true
---

# Skill: Prospecção de Leads (Híbrida)

O comando `/prospectar` aciona o motor de busca estruturada de leads (Google Maps via Apify MCP), extrai os dados, aplica filtros rigorosos e salva o resultado no banco SQLite local.

## Instruções de Uso

Quando o usuário acionar `/prospectar [termo de busca] [quantidade_opcional]`:

1. **Ação**: Execute o script determinístico em background utilizando o terminal do usuário.
2. **Comando**: 
   ```bash
   python tools/run_prospeccao.py "<termo_de_busca>" <quantidade>
   ```
   *(Se a quantidade não for fornecida, use o padrão do script, ex: 20).*

3. **Resposta do Agente**:
   - Informe ao usuário que a raspagem híbrida foi iniciada através do Apify (via `run_prospeccao.py`).
   - Oriente-o de que o processo rodará em background e, ao terminar, o arquivo `prospector.db` e o `dashboard.html` refletirão os novos leads (que passaram no rigoroso filtro de nota e site).

## Regras e Restrições
- A execução do modelo generativo (IA) está **desabilitada** para a extração em si; o trabalho sujo é 100% repassado ao script Python e à Apify.
- Se a extração falhar por falta de Token, lembre o usuário de adicionar `"apify_token"` em `prospector-config.json`.
