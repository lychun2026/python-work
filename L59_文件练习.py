59#刘宇淳 2026.10.17
from pathlib import Path
path=Path('text_files/三字经.txt')
content=path.read_text(encoding='utf-8')
text=''
for line in content.splitlines():
    text+=line

print(text.count('學'))