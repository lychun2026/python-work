61.#保存和读取用户生成的数据 刘宇淳 2026.10.18
from pathlib import Path
import json

path=Path('text_files/username.json')

if path.exists():
    contents=path.read_text()
    name=json.loads(contents)
    print(f'Welcome back,{name.title()}!')

else:
    username=input("What's your name?")
    contents=json.dumps(username)
    path.write_text(contents)
    print(f"We'll remember you when you back,{username}!")