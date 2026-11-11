52.#刘宇淳 10.2 
from pathlib import Path
path=Path('text_files/Python总结.text')
contents=path.read_text().rstrip()
print(contents)     #整段读写

for line in contents.splitlines():
    print('\n',line)    #一行一行读写

new_contents=contents.replace('Python','C').lstrip()
#将原文件中部分词替换（python替换到C）
print('\n',new_contents)