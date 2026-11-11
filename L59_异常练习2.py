59.#2026.10.16 刘宇淳
from pathlib import Path

try:
    path_1=Path('text_files/cats.txt')
    content_1=path_1.read_text(encoding='utf-8')
except FileNotFoundError:
    print('File is not found')
else:
    for cat in content_1.splitlines():
        print(cat.lower())

print('-'*20)
try:
    path_2=Path('text_files/dogs.txt')
    content_2=path_2.read_text(encoding='utf-8')
except FileNotFoundError:
    pass
else:
    for dog in content_2.splitlines():
        print(dog.lower())

