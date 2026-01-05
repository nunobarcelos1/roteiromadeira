import os
import re

PROJECT_DIR = "project_turismo_iniciante"

# Padrão para encontrar o bloco de links antigos que queremos remover
# Começa com <li>Geral e termina com a última </ul> antes do </div> do sidebar
OLD_SIDEBAR_PATTERN = re.compile(r'<li>Geral.*?<\/ul>\s*<\/li>\s*<\/ul>', re.DOTALL)

# Padrão para encontrar e remover o segundo <h2>Menu Principal</h2> e o <ul> que o segue
DUPLICATE_MENU_PATTERN = re.compile(r'<h2>Menu Principal<\/h2>\s*<ul>\s*<li><a href="index.html">Início \(Dashboard\)<\/a><\/li>.*?<\/ul>', re.DOTALL)

# Padrão para encontrar e remover o bloco de links de "Lugares para ver" e "Coisas para Fazer" e "Inspiração de Viagem"
OLD_LINKS_PATTERN = re.compile(r'<li>Lugares para ver.*?<\/ul>\s*<\/li>', re.DOTALL)
OLD_LINKS_PATTERN_2 = re.compile(r'<li>Coisas para Fazer.*?<\/ul>\s*<\/li>', re.DOTALL)
OLD_LINKS_PATTERN_3 = re.compile(r'<li>Inspiração de Viagem.*?<\/ul>\s*<\/li>', re.DOTALL)


for filename in os.listdir(PROJECT_DIR):
    if filename.endswith(".html") and filename != "login.html":
        filepath = os.path.join(PROJECT_DIR, filename)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 1. Remover o bloco longo de links antigos (<li>Geral...</ul>)
        content = OLD_SIDEBAR_PATTERN.sub('', content)
        
        # 2. Remover o segundo <h2>Menu Principal</h2> e o <ul> que o segue (se existir)
        content = DUPLICATE_MENU_PATTERN.sub('', content)
        
        # 3. Remover os blocos de links de "Lugares para ver", "Coisas para Fazer" e "Inspiração de Viagem"
        content = OLD_LINKS_PATTERN.sub('', content)
        content = OLD_LINKS_PATTERN_2.sub('', content)
        content = OLD_LINKS_PATTERN_3.sub('', content)
        
        # 4. Limpar linhas vazias dentro do sidebar
        content = re.sub(r'\n\s*\n', '\n', content)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

print("Sidebar limpo em todos os ficheiros HTML, exceto login.html.")
