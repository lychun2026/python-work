from pathlib import Path

def count_words(path):
    """计算一个文件大致包含多少个单词"""
    try:
        contents=path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f'Sorry,the file {path} does not exist.')
    else:
        #计算文件大致包含多少多少个单词
        print(f"The file {path} has {len(contents)} words.")

files=['text_files/三字经.txt','text_files/pi_digist.txt','text_files/guests_book.txt']
for file in files:
    count_words(Path(file))