60#存储数据 2026.10.17
#利用json读取数据
from pathlib import Path
import json

path=Path('text_files/客人名单.json')
contents=path.read_text(encoding='utf-8')
guests=json.loads(contents)
print(guests)