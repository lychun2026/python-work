62#重构 刘宇淳 2026.10.18
from pathlib import Path
import json

def get_stored_username(path):
    "如果存储了用户名,就获取它"
    if path.exists():
        contents=path.read_text()             #读
        username=json.loads(contents)         #转
        return username                       #回
    else:
        return None

def save_new_data(path):
    """提示新用户输入用户名,并存储输入"""
    username=input("What's your name:")      #输
    content=json.dumps(username)             #转
    path.write_text(content)                 #写
    return username

def greet_user():
    """向用户打招呼"""
    path=Path('text_files/username.json')        #为支函数确认path
    username=get_stored_username(path)      #获取用户名
    if username:
        print(f"Welcome back,{username}")
    else:                 
        username=save_new_data(path)
        print(f"We'll remember you when you back,{username}!")

greet_user()