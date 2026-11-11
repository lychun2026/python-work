53#刘宇淳 2026.10.13
from pathlib import Path

path=Path('text_files/programming.txt')
#write_text()函数会自动创建不存在文件，无需提前创建
path.write_text('I love programming!')
path.write_text(str(5201314))
#写入数值需要用str()转化为字符形式
#多次用write_text()写入单行，前面的会被覆盖，最终保留最后一次写入

content='I love programming.\n'
content+='I love creating new things.\n'
content+="I also love working with data."
path.write_text(content)
#一次写入多行