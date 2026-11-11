37.#函数和While循环
def make_profile(role,weapon):
    """字典存储角色信息"""
    profile={}
    profile[role]=weapon
    return profile
all_profile={}
print("收集角色信息！(输入'q'结束收集)")
while True:
        role=input('请输入角色名：').strip()
        if role=='q':
            break 
        weapon=input('请输入武器名：').strip()
        new_profile=make_profile(role,weapon or'神秘学，小子！')
        all_profile.update(new_profile)
print('\n收集完毕！')
for r,w in all_profile.items():
    print('执行测试')
    print(f'{r.title()}:{w}')
