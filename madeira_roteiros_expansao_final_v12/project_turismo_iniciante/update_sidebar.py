import os
import re

NEW_SIDEBAR_CONTENT = """
        <h2>Menu Principal</h2>
        <ul>
            <li><a href="index.html">Início (Dashboard)</a></li>
            <li><a href="carrinho.html">Carrinho de Compras</a></li>
            <li><a href="favoritos.html">Favoritos</a></li>
            <li><a href="notificacoes.html">Notificações</a></li>
            <li><a href="roteiro.html">Roteiro</a></li>
        </ul>
        
        <h2>Fluxo de Reserva</h2>
        <ul>
            <li><a href="login.html">1. Login/Dados</a></li>
            <li><a href="datas.html">2. Datas da Viagem</a></li>
            <li><a href="preferencias.html">3. Preferências</a></li>
            <li><a href="agencias.html">4. Agências</a></li>
            <li><a href="rentacar.html">5. Rent-a-Car</a></li>
            <li><a href="casas.html">6. Alojamento</a></li>
            <li><a href="atividades.html">7. Atividades Diárias</a></li>
            <li><a href="reserva.html">8. Resumo e Reserva</a></li>
        </ul>
"""

PROJECT_DIR = "project_turismo_iniciante"
sidebar_pattern = re.compile(r'(<div id="sidebar">)(.*?)(<\/div>)', re.DOTALL)

for filename in os.listdir(PROJECT_DIR):
    if filename.endswith(".html") and filename != "login.html":
        filepath = os.path.join(PROJECT_DIR, filename)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        match = sidebar_pattern.search(content)
        
        if match:
            # Substituir o conteúdo entre <div id="sidebar"> e </div>
            new_content = content[:match.start(2)] + NEW_SIDEBAR_CONTENT + content[match.end(2):]
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)

print("Sidebar atualizado em todos os ficheiros HTML, exceto login.html.")
