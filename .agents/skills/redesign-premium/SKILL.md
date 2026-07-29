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
