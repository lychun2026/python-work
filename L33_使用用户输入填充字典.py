33.#使用用户输入填充字典 刘宇淳 2026.9.1
print("这是一个“你最喜欢的食物”调查问卷！")
responses={}
flag=True
while flag:
    name=input('请输入你的名字：')
    food=input('你最喜欢的食物是:')
    responses[name]=food  #字典是无序的，依靠键值对检索
    while True:
        repeat=input('还有人想要参与调查吗?(yes/no)').strip().lower()   #strip和lower防止空格误触和统一大小写
        if repeat=='no':
            print('谢谢参与！')
            flag=False
            break  #跳出内循环（也可以设两个不同的flag分别用于内循环和外循环 或 连用break）
        elif repeat=='yes':
            break
        else:  #阻碍非规范输入
            print('输入错误，请重新输入！（您只能输入yes/no)')
            continue #继续内循环，询问是否继续调查

print('调查完毕!显示一下调查结果~：')
for participate,answer in responses.items():
    print(f'{participate}:{answer}')
        
        
