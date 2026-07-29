import sqlite3
import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'prospector.db')
LEADS_MD = os.path.join(BASE_DIR, 'leads.md')

leads = [
    {
        'slug': 'sorriso-perfeito-macapa',
        'nome': 'Clínica Odontológica Sorriso Perfeito',
        'nicho': 'dentista',
        'cidade': 'Macapá',
        'nota': 4.8,
        'avaliacoes': 120,
        'email': 'contato@sorrisoperfeitomacapa.com.br',
        'telefone': '(96) 3222-1111',
        'whatsapp': '5596988881111',
        'siteAntigo': 'http://sorrisoperfeitomacapa.wixsite.com/inicio',
        'motivo': 'Site no Wix lento, sem adaptação para celular e layout datado de 2015.',
        'status': 'novo',
        'urlNova': '',
        'dataProposta': '',
        'valor': 0,
        'obs': '',
        'contratoStatus': 'pendente',
        'contratoEm': '',
        'manutencao': 0,
        'pago': 0,
        'docCliente': '',
        'endCliente': ''
    },
    {
        'slug': 'odontologia-avancada-ap',
        'nome': 'Odontologia Avançada AP',
        'nicho': 'dentista',
        'cidade': 'Macapá',
        'nota': 4.9,
        'avaliacoes': 55,
        'email': 'atendimento@odontoavancada.ap',
        'telefone': '(96) 3333-2222',
        'whatsapp': '5596999992222',
        'siteAntigo': 'http://odontoavancada.ap',
        'motivo': 'Sem botões de WhatsApp, cores escuras e fotos genéricas de banco de imagens.',
        'status': 'novo',
        'urlNova': '',
        'dataProposta': '',
        'valor': 0,
        'obs': '',
        'contratoStatus': 'pendente',
        'contratoEm': '',
        'manutencao': 0,
        'pago': 0,
        'docCliente': '',
        'endCliente': ''
    },
    {
        'slug': 'dr-carlos-dentista',
        'nome': 'Dr. Carlos - Cirurgião Dentista',
        'nicho': 'dentista',
        'cidade': 'Macapá',
        'nota': 4.7,
        'avaliacoes': 88,
        'email': 'drcarlos.dentista@gmail.com',
        'telefone': '(96) 3444-3333',
        'whatsapp': '5596977773333',
        'siteAntigo': 'http://drcarlosdentista.com',
        'motivo': 'Página única extremamente longa (textão), sem prova social ou depoimentos de pacientes.',
        'status': 'novo',
        'urlNova': '',
        'dataProposta': '',
        'valor': 0,
        'obs': '',
        'contratoStatus': 'pendente',
        'contratoEm': '',
        'manutencao': 0,
        'pago': 0,
        'docCliente': '',
        'endCliente': ''
    }
]

CAMPOS = [
    'slug', 'nome', 'nicho', 'cidade', 'nota', 'avaliacoes', 'email', 'telefone', 'whatsapp',
    'siteAntigo', 'motivo', 'status', 'urlNova', 'dataProposta', 'valor', 'obs',
    'contratoStatus', 'contratoEm', 'manutencao', 'pago', 'docCliente', 'endCliente'
]

def main():
    # Insert to SQLite
    c = sqlite3.connect(DB_PATH)
    for l in leads:
        c.execute('INSERT OR REPLACE INTO leads (%s) VALUES (%s)' % (','.join(CAMPOS), ','.join('?'*len(CAMPOS))),
                  [l.get(k) for k in CAMPOS])
    c.commit()
    c.close()
    
    # Update leads.md
    with open(LEADS_MD, 'w', encoding='utf-8') as f:
        f.write("# Leads Prospector — Lista de Trabalho Local\n\n")
        f.write("| Slug | Nome | Nicho | Cidade | Nota | Avaliações | E-mail | WhatsApp | Status | Site Antigo |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for l in leads:
            f.write(f"| {l['slug']} | {l['nome']} | {l['nicho']} | {l['cidade']} | {l['nota']} | {l['avaliacoes']} | {l['email']} | {l['whatsapp']} | {l['status']} | {l['siteAntigo']} |\n")

    print(f"3 leads de teste injetados no prospector.db e leads.md.")

if __name__ == '__main__':
    main()
