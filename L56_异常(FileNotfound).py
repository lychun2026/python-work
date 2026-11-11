57#刘宇淳 2026.10.13
from pathlib import Path
path=Path('text_files/三字经.txt')

try:
    contents=path.read_text(encoding='utf-8')
except FileNotFoundError:
    print(f'Sorry,the file {path} does not exist.')
else:
    print(f"The file {path} has {len(contents)} words.")
    print(repr(contents[:500]))

    target = "玉不琢，不成器"
    pos = contents.find(target)
    
    if pos != -1:
        print(f"\n首次出现位置：第 {pos} 个字符处（索引从0开始）")
        print(f"后面紧接着的内容：{contents[pos:pos+20]}")
    else:
        print("未找到该词语")