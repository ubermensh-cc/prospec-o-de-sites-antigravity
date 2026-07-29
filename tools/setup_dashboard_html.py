#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
setup_dashboard_html.py — Copia e prepara o dashboard.html para uso no workspace.
"""
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE_DIR, 'base do projeto', 'PROPECTOR-DE-SITES-', 'prospector-de-sites', 'skills', 'dashboard-leads', 'references', 'dashboard-template.html')
DST = os.path.join(BASE_DIR, 'dashboard.html')

if os.path.exists(SRC):
    with open(SRC, 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace('__DADOS__', '{"leads": []}')
    with open(DST, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"[OK] dashboard.html criado em: {DST}")
else:
    print(f"[AVISO] Arquivo base {SRC} não encontrado.")
