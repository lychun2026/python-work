63#刘宇淳 2026.10.19
from pathlib import Path
import json

path=Path('text_files/favourite_number.json')
if path.exists():
    contents=path.read_text()
    num=json.loads(contents)
    print(f"I know your favourite number! It's {num}.")

else:
    prompt="What's your favourite number? \nTell me!:"
    num=input(prompt)
    contents=json.dumps(num)
    path.write_text(contents)
    print(f"An interesting number,We'll remember it!")


#错误步骤：1.把write_text()与read_text()搞混，且改回来后忘加contents
#         2.存储信息后缺乏互动，用户体验差