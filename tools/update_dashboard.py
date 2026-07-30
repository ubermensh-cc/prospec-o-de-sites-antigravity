import sqlite3
import json
import re

def update_dashboard():
    # Load data from DB
    conn = sqlite3.connect('prospector.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM leads')
    rows = [dict(row) for row in c.fetchall()]
    conn.close()
    
    # Read HTML
    with open('dashboard.html', 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Build JSON
    json_data = json.dumps({'leads': rows}, ensure_ascii=False)
    
    # Replace content inside <script id="dados" type="application/json">...</script>
    pattern = re.compile(r'<script id="dados" type="application/json">.*?</script>', re.DOTALL)
    replacement = f'<script id="dados" type="application/json">{json_data}</script>'
    
    new_html = pattern.sub(replacement, html)
    
    # Save back
    with open('dashboard.html', 'w', encoding='utf-8') as f:
        f.write(new_html)
        
    print(f"Dashboard atualizado com sucesso. Total de leads injetados: {len(rows)}")

if __name__ == '__main__':
    update_dashboard()
