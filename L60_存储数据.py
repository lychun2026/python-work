60#存储数据 刘宇淳 2026.10.17
#利用json写入数据
from pathlib import Path
import json

guests=["misaka","kuroko",'nozomi',"mizore"]
path=Path('text_files/客人名单.json')
contents=json.dumps(guests)
path.write_text(contents)