54#刘宇淳 2026.10.13
from pathlib import Path
path=Path('text_files/guests_book.txt')
content=''
count=1

while True:
    guest_name=input("请输入客人的姓名(输入'q'结束):").strip()
    if guest_name=='q':
        break
    content+=f"{count}.{guest_name}\n"
    count+=1

if content=='':
    print("您似乎未记录到任何客人...")
else:
    path.write_text(content,encoding='utf-8')
    print("记录成功,文件已储存至gueats_book.txt")