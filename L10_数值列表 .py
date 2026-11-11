#数值列表 刘宇淳 2026.8.23
#一.使用range创造数值列表 （range含前不含后）
#1.使用list（）函数
numbers=list(range(0,13,2))
for num in numbers:
    print(num)
#2.对range（）生成的数值运算并加到列表中
squares=[]
for value in range(1,5):
    squares.append(value**2)
print(squares)
#二.数值列表计算
#min() max() sum()函数
digists=[0,8,9,3,5,1]
print(min(digists),max(digists),sum(digists))
#三.列表推导式
squares=[value**2 for value in range(1,5)]
print(squares)