30.#while练习
print('请输入年龄以便查询您观影所需的票价')
while True:
    age=int(input('年龄:'))
    if age<0 or age>120:
        print('请重新输入！')
        continue
    elif age<3:
        prize=0
    elif age<12:
        prize=10
    else:
        prize=15
    print(f'您的票价为{prize}$')
    