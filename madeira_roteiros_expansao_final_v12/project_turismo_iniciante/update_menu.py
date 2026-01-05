import os
import re

menu_content = """
            <h2>Menu Principal</h2>
            <ul>
                <li><a href="index.html">Início (Dashboard)</a></li>
                
                <li>Geral
                    <ul>
                        <li><a href="geral_preferencias.html">Preferências</a></li>
                        <li><a href="geral_dados_pessoais.html">Dados Pessoais</a></li>
                        <li><a href="geral_privacidade.html">Privacidade</a></li>
                        <li><a href="geral_ajuda.html">Ajuda</a></li>
                    </ul>
                </li>

                <li>Lugares para ver
                    <ul>
                        <li><a href="lugares_principais.html">Principais Atrações</a></li>
                        <li><a href="lugares_norte.html">Costa Norte</a></li>
                        <li><a href="lugares_sul.html">Costa Sul</a></li>
                        <li><a href="lugares_porto_santo.html">Porto Santo</a></li>
                        <li><a href="lugares_capital.html">Capital</a></li>
                    </ul>
                </li>

                <li>Coisas para Fazer
                    <ul>
                        <li><a href="coisas_melhores.html">Melhores experiências</a></li>
                        <li><a href="coisas_norte.html">Costa Norte</a></li>
                        <li><a href="coisas_sul.html">Costa Sul</a></li>
                        <li><a href="coisas_porto_santo.html">Porto Santo</a></li>
                        <li><a href="coisas_capital.html">Capital</a></li>
                    </ul>
                </li>

                <li>Inspiração de Viagem
                    <ul>
                        <li><a href="inspiracao_tendencias.html">Tendências</a></li>
                        <li><a href="inspiracao_melhores_lugares.html">Melhores lugares a visitar</a></li>
                        <li><a href="inspiracao_festas.html">Festas e Arraiais</a></li>
                        <li><a href="inspiracao_gastronomia.html">Gastronomia</a></li>
                        <li><a href="inspiracao_trilhos.html">Trilhos e levadas</a></li>
                        <li><a href="inspiracao_natureza.html">Natureza</a></li>
                        <li><a href="inspiracao_cultura.html">Cultura</a></li>
                        <li><a href="inspiracao_desportos.html">Desportos</a></li>
                        <li><a href="inspiracao_guia_norte.html">Guia de viagem da Costa Norte</a></li>
                        <li><a href="inspiracao_guia_sul.html">Guia de viagem da Costa Sul</a></li>
                        <li><a href="inspiracao_guia_porto_santo.html">Guia de viagem do Porto Santo</a></li>
                        <li><a href="inspiracao_guia_capital.html">Guia de viagem da Capital</a></li>
                    </ul>
                </li>
            </ul>
"""

def update_menu_in_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Regex para encontrar o bloco do menu dentro de <div id="sidebar">
    # O padrão procura por <div id="sidebar"> seguido por qualquer coisa até </div>
    # O re.DOTALL permite que . corresponda a novas linhas
    pattern = r'(<div id="sidebar">)(.*?)(<\/div>)'
    
    # O novo conteúdo da sidebar será a tag de abertura, o novo menu e a tag de fecho
    new_sidebar_content = r'\1\n' + menu_content + r'\n\3'

    # Substituir o conteúdo da sidebar
    new_content = re.sub(pattern, new_sidebar_content, content, 1, re.DOTALL)

    if new_content == content:
        print(f"ERRO: Menu não encontrado ou não substituído em {filepath}")
        return False

    with open(filepath, 'w') as f:
        f.write(new_content)
    return True

project_dir = 'project_turismo_iniciante'
html_files = [f for f in os.listdir(project_dir) if f.endswith('.html')]

# Excluir index.html que já está correto
files_to_update = [f for f in html_files if f != 'index.html']

for filename in files_to_update:
    filepath = os.path.join(project_dir, filename)
    update_menu_in_file(filepath)

print(f"Menu atualizado em {len(files_to_update)} ficheiros.")
