#2026.10.24
# 刘宇淳（搞错全局变量与局部变量)&deepseek(简化代码，提取数据到全局大字典，并设置循环)
from pathlib import Path
import json
path=Path('text_files/user_dictionaries.json')
user_dictionaries={}        #大字典，用于存储所有用户

# 🌟 步骤1：程序一开始，如果文件存在，先把老数据读进来！
if path.exists():
    contents = path.read_text()
    if contents: # 防止文件为空报错
        user_dictionaries = json.loads(contents)


def collect_data(user_name,path):
    """收集用户名、年龄和专业，以字典形式储存"""
    print(f"请填写个人信息————")
    user_dic={}             #小字典，用于存储单个用户
    
    user_dic['name']=user_name
    user_dic['age']=input('你的年龄为？：')    
    user_dic['major']=input('你的专业是？：')        #收集小字典信息
    user_dictionaries[user_name]=user_dic      #把小字典存到大字典里，其键为用户名
    
    
    contents=json.dumps(user_dictionaries, ensure_ascii=False, indent=4)
    path.write_text(contents)                   #存储大字典

    print('信息收集完毕！')

def greet_user(path):
    """检验新老用户"""
    user_name=input("请输入你的用户名：\n(输入‘q’退出)").lower().strip() 
    if user_name=='q':
        return False

    if user_name in user_dictionaries:
        print(f'欢迎回来，{user_name}!')
    else:
        collect_data(user_name,path)
    return True

while True:
    if not greet_user(path):
        break