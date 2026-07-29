#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
init_db.py — Ferramenta determinística de inicialização e schema do SQLite (prospector.db).
Compatível com V.L.A.E.G. (Camada 3: Ferramentas).
"""
import os
import sys
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'prospector.db')

CAMPOS = [
    'slug', 'nome', 'nicho', 'cidade', 'nota', 'avaliacoes', 'email', 'telefone', 'whatsapp',
    'siteAntigo', 'motivo', 'status', 'urlNova', 'dataProposta', 'valor', 'obs',
    'contratoStatus', 'contratoEm', 'manutencao', 'pago', 'docCliente', 'endCliente'
]

def init_db(db_path=DB_PATH):
    """Cria a tabela de leads se não existir e garante que todas as colunas estejam presentes."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            slug TEXT PRIMARY KEY,
            nome TEXT,
            nicho TEXT,
            cidade TEXT,
            nota REAL,
            avaliacoes INTEGER,
            email TEXT,
            telefone TEXT,
            whatsapp TEXT,
            siteAntigo TEXT,
            motivo TEXT,
            status TEXT DEFAULT 'novo',
            urlNova TEXT,
            dataProposta TEXT,
            valor REAL,
            obs TEXT,
            contratoStatus TEXT DEFAULT 'pendente',
            contratoEm TEXT,
            manutencao REAL,
            pago INTEGER DEFAULT 0,
            docCliente TEXT,
            endCliente TEXT,
            atualizado TEXT DEFAULT (datetime('now', 'localtime'))
        )
    ''')
    
    # Garantia de colunas adicionais para bancos legados
    colunas_extras = [
        ('contratoStatus', "TEXT DEFAULT 'pendente'"),
        ('contratoEm', 'TEXT'),
        ('manutencao', 'REAL'),
        ('pago', 'INTEGER DEFAULT 0'),
        ('docCliente', 'TEXT'),
        ('endCliente', 'TEXT')
    ]
    for col, tipo in colunas_extras:
        try:
            cursor.execute(f'ALTER TABLE leads ADD COLUMN {col} {tipo}')
        except sqlite3.OperationalError:
            pass  # Coluna já existe
            
    conn.commit()
    conn.close()
    print(f"[OK] Banco SQLite inicializado com sucesso em: {db_path}")

if __name__ == '__main__':
    init_db()
