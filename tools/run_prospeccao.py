#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_prospeccao.py — Ferramenta determinística para prospecção no Google Maps via Apify MCP.
Compatível com V.L.A.E.G. (Fase 3).
"""

import os
import sys
import json
import sqlite3
import re
from apify_client import ApifyClient
from datetime import datetime

# Configurações de caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'prospector.db')
CONFIG_PATH = os.path.join(BASE_DIR, 'prospector-config.json')

# Ator recomendado para Google Maps na Apify
ACTOR_ID = "compass/crawler-google-places"

def carregar_config():
    if not os.path.exists(CONFIG_PATH):
        print(f"[ERRO] Arquivo de configuração não encontrado: {CONFIG_PATH}")
        sys.exit(1)
    with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

def extrair_slug(nome):
    """Cria um slug simples a partir do nome da empresa."""
    slug = nome.lower()
    slug = re.sub(r'[^a-z0-9]+', '-', slug)
    return slug.strip('-')

def validar_email(email):
    """Futuramente integrará com Email Verification MCP. Por ora, validação simples."""
    if not email:
        return False
    padrao = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(padrao, email) is not None

def run_prospeccao(termo_busca, max_leads=20):
    config = carregar_config()
    
    # Extrai o token do bloco mcps
    apify_token = config.get("mcps", {}).get("apify_token", "")
    
    if not apify_token:
        print("[ERRO] Token da Apify não encontrado.")
        print("-> Por favor, adicione seu 'apify_token' em 'prospector-config.json' na seção 'mcps'.")
        sys.exit(1)
        
    print(f"[*] Iniciando extração no Google Maps via Apify para: '{termo_busca}'")
    print(f"[*] Limite solicitado de resultados: {max_leads}")
    
    client = ApifyClient(apify_token)
    
    # Prepara o payload para o ator compass/crawler-google-places
    run_input = {
        "searchStringsArray": [termo_busca],
        "maxCrawledPlacesPerSearch": max_leads,
        "language": "pt-BR",
        "region": "BR",
    }
    
    try:
        print("[*] Aguardando a Apify processar... (Isso pode levar alguns minutos)")
        run = client.actor(ACTOR_ID).call(run_input=run_input)
        dataset_id = run["defaultDatasetId"]
        
        items = list(client.dataset(dataset_id).iterate_items())
        print(f"[+] Extração concluída. {len(items)} locais encontrados brutos.")
        
        salvar_no_banco(items)
        
    except Exception as e:
        print(f"[ERRO] Falha ao comunicar com a Apify: {e}")

def salvar_no_banco(items):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    leads_inseridos = 0
    leads_descartados = 0
    
    for item in items:
        # Extração de dados
        nome = item.get("title", "")
        nota = item.get("totalScore", 0.0)
        avaliacoes = item.get("reviewsCount", 0)
        website = item.get("website", "")
        telefone = item.get("phoneUnformatted", "")
        email = "" # O scraper de maps puro raramente traz email, mas preparamos
        
        # Filtros de Qualidade (Regra de Ouro)
        # Nota >= 4.7 e Avaliações >= 40 e Tem Site
        if nota >= 4.7 and avaliacoes >= 40 and website:
            slug = extrair_slug(nome)
            
            # Checa se já existe
            cursor.execute("SELECT slug FROM leads WHERE slug = ?", (slug,))
            if cursor.fetchone():
                continue # Já existe, ignora
                
            nicho = "indefinido" # Poderia ser inferido, deixaremos genérico por ora
            cidade = item.get("city", "") or item.get("neighborhood", "")
            
            try:
                cursor.execute("""
                    INSERT INTO leads (slug, nome, nicho, cidade, nota, avaliacoes, email, telefone, siteAntigo, status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (slug, nome, nicho, cidade, nota, avaliacoes, email, telefone, website, 'novo'))
                leads_inseridos += 1
            except sqlite3.Error as e:
                print(f"Erro ao inserir {slug}: {e}")
        else:
            leads_descartados += 1
            
    conn.commit()
    conn.close()
    
    print(f"\n[RESUMO DA PROSPECÇÃO]")
    print(f"- Leads brutos analisados: {len(items)}")
    print(f"- Leads ignorados (Filtro <4.7 nota, <40 avaliações ou sem site): {leads_descartados}")
    print(f"- Novos Leads inseridos no Banco de Dados: {leads_inseridos}")
    print("[!] O painel Kanban (dashboard.html) pode ser atualizado.")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python run_prospeccao.py \"termo de busca\" [max_leads]")
        print("Exemplo: python run_prospeccao.py \"clinicas odontologicas em sao paulo\" 20")
        sys.exit(1)
        
    termo = sys.argv[1]
    maximo = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    
    run_prospeccao(termo, maximo)
