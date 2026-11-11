35#函数 2026.9.5 刘宇淳
1.#定义函数并传递信息
def greet_user(name):
    """向用户打招呼"""
    print(f'Hello!,{name.title()}')
#name=input('Who are you?:')
#greet_user(name)

2.#传递实参
#（1）位置实参 （2）关键字实参  （3）默认值
1.#使用 or 显示默认值
def character_profile_1(role,weapon):
    """显示角色信息"""
    print(f"{role.title()}'s weapon is {weapon}.")

role=input('请输入角色：').strip()
weapon=input('请输入武器：').strip()
character_profile_1(role=role,weapon=weapon or '神秘学，小子！')

2.#使用if
def character_profile(role, weapon=None):
    """显示角色信息"""
    if weapon is None or weapon == '':
        weapon = '神秘学，小子！ '
    print(f"{role.title()}'s weapon is {weapon}.")

def make_shirt(size,message='I love python!'):
    print(f'Your size is [{size}]\nand the sentence to be printed is\n{message}')
make_shirt('large','hello')