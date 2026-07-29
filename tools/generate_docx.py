#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_docx.py — Gerador determinístico de contrato .docx travado.
Compatível com V.L.A.E.G. (Camada 3: Ferramentas).
"""
import json
import sys
import os

try:
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

PID = [100]

def par(doc, texto='', bold=False, center=False, size=11, antes=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    p.paragraph_format.space_after = Pt(6)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    if texto:
        r = p.add_run(texto)
        r.bold = bold
        r.font.size = Pt(size)
        r.font.name = 'Georgia'
    return p

def run(p, texto, bold=False, size=11):
    r = p.add_run(texto)
    r.bold = bold
    r.font.size = Pt(size)
    r.font.name = 'Georgia'
    return r

def editavel(p, texto):
    """Insere um trecho que o cliente PODE editar (permStart/permEnd, grupo everyone)."""
    PID[0] += 1
    pid = str(PID[0])
    ps = OxmlElement('w:permStart')
    ps.set(qn('w:id'), pid)
    ps.set(qn('w:edGrp'), 'everyone')
    p._p.append(ps)
    r = run(p, texto)
    r.font.highlight_color = 7  # amarelo: mostra onde preencher
    pe = OxmlElement('w:permEnd')
    pe.set(qn('w:id'), pid)
    p._p.append(pe)

def campo(p, valor, rotulo):
    if 'preencher' in (valor or '').lower() or not valor:
        editavel(p, f' [{rotulo}: preencher aqui] ')
    else:
        run(p, valor)

def gerar_contrato_docx(json_data_path, output_docx_path):
    if not DOCX_AVAILABLE:
        print("[ERRO] Biblioteca python-docx não instalada. Execute: pip install python-docx")
        sys.exit(1)

    with open(json_data_path, 'r', encoding='utf-8') as f:
        d = json.load(f)

    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Cm(2.2)
        s.left_margin = s.right_margin = Cm(2.2)

    par(doc, 'CONTRATO DE PRESTAÇÃO DE SERVIÇOS', bold=True, center=True, size=13)
    par(doc, 'CRIAÇÃO E PUBLICAÇÃO DE PÁGINA NA INTERNET', bold=True, center=True, size=11)

    p = par(doc)
    run(p, 'CONTRATANTE: ', bold=True)
    run(p, d.get('NOME_CLIENTE', 'Cliente') + ', ' + d.get('CPF_CNPJ_CLIENTE_LABEL', 'CPF/CNPJ') + ' nº ')
    campo(p, d.get('CPF_CNPJ_CLIENTE'), 'CPF/CNPJ')
    run(p, ', com endereço em ')
    campo(p, d.get('ENDERECO_CLIENTE'), 'endereço')
    run(p, ', ' + d.get('CIDADE_UF_CLIENTE', 'Cidade/UF') + '.')

    p = par(doc)
    run(p, 'CONTRATADO(A): ', bold=True)
    run(p, f"{d.get('NOME_PRESTADOR', 'Prestador')}, {d.get('CPF_CNPJ_PRESTADOR_LABEL', 'CPF/CNPJ')} nº {d.get('CPF_CNPJ_PRESTADOR', '000.000.000-00')}, com endereço em {d.get('ENDERECO_PRESTADOR', 'Endereço')}, {d.get('CIDADE_UF_PRESTADOR', 'Cidade/UF')}.")

    par(doc, 'As partes acima identificadas celebram o presente contrato de prestação de serviços, que se regerá pelas cláusulas seguintes.')

    def clausula(n, titulo, texto):
        par(doc, f'Cláusula {n}ª — {titulo}', bold=True, antes=12)
        par(doc, texto)

    clausula(1, 'Do objeto', f"O presente contrato tem por objeto a criação de nova versão da página na internet do CONTRATANTE ({d.get('URL_SITE_ANTIGO', '')}), incluindo: redesign completo do layout com manutenção da identidade visual (logotipo, cores e imagens fornecidas), redação aprimorada do conteúdo existente, adaptação para dispositivos móveis e publicação da página no endereço {d.get('URL_PUBLICADA', '')}.")
    clausula(2, 'Do valor e forma de pagamento', f"Pelos serviços descritos na Cláusula 1ª, o CONTRATANTE pagará ao CONTRATADO(A) o valor total de R$ {d.get('VALOR', '0,00')} ({d.get('VALOR_EXTENSO', 'zero reais')}), na seguinte forma: {d.get('FORMA_PAGAMENTO', 'à vista')}.")
    clausula(3, 'Do prazo de entrega', f"A página em sua versão final será entregue e publicada em até {d.get('PRAZO_ENTREGA', '5 dias úteis')} a contar da assinatura deste contrato e do fornecimento, pelo CONTRATANTE, dos materiais e aprovações necessários. Está incluída {d.get('RODADAS_AJUSTES', '1')} rodada(s) de ajustes de texto e imagens após a entrega.")
    
    n = 4
    if d.get('MANUTENCAO'):
        clausula(4, 'Da manutenção mensal', f"O CONTRATANTE contrata ainda o serviço de manutenção mensal da página (hospedagem, pequenas atualizações de texto/imagens e suporte), pelo valor de R$ {d.get('VALOR_MANUTENCAO', '0,00')} mensais, com vigência a partir da publicação e renovação automática mensal.")
        n = 5
        
    clausula(n, 'Do conteúdo e responsabilidades', 'O CONTRATANTE declara ser titular ou possuir autorização de uso de todos os textos, imagens, logotipo e informações fornecidos, responsabilizando-se pela veracidade das informações profissionais divulgadas. O CONTRATADO(A) compromete-se a não inserir na página informações não fornecidas ou não aprovadas pelo CONTRATANTE.')
    clausula(n+1, 'Da hospedagem e domínio', d.get('TEXTO_HOSPEDAGEM', 'Incluso na hospedagem do prestador.'))
    clausula(n+2, 'Da rescisão', 'Este contrato poderá ser rescindido por qualquer das partes mediante comunicação por escrito. Em caso de rescisão pelo CONTRATANTE após o início dos trabalhos, será devido o valor proporcional aos serviços já executados.')
    clausula(n+3, 'Do foro', f"Fica eleito o foro da comarca de {d.get('CIDADE_FORO', 'São Paulo/SP')} para dirimir quaisquer controvérsias oriundas deste contrato.")

    p = par(doc, antes=18)
    run(p, d.get('CIDADE_ASSINATURA', 'São Paulo') + ', ')
    editavel(p, ' [data] ')
    run(p, '.')

    par(doc, '', antes=24)
    p = par(doc, antes=18)
    run(p, '__________________________________________')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = par(doc, antes=0)
    run(p, d.get('NOME_CLIENTE', 'Cliente') + ' — Contratante  ', bold=True)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    editavel(p, ' [assine aqui] ')
    p = par(doc, antes=18)
    run(p, '__________________________________________')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = par(doc, antes=0, center=True)
    run(p, d.get('NOME_PRESTADOR', 'Prestador') + ' — Contratado(a)', bold=True)

    par(doc, 'Este documento é uma minuta base gerada automaticamente. Recomenda-se a revisão por profissional jurídico antes da assinatura. Gerado pelo sistema Prospector de Sites.', size=8, antes=20)

    # PROTEÇÃO: somente leitura, exceto as regiões permitidas
    dp = OxmlElement('w:documentProtection')
    dp.set(qn('w:edit'), 'readOnly')
    dp.set(qn('w:enforcement'), '1')
    doc.settings.element.append(dp)

    doc.save(output_docx_path)
    print(f"[OK] Contrato DOCX travado gerado em: {output_docx_path}")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: py tools/generate_docx.py dados.json saida.docx")
        sys.exit(1)
    gerar_contrato_docx(sys.argv[1], sys.argv[2])
