#使用if语句处理列表 刘宇淳 2026.8.28
#1.特殊值处理
guests=["misaka","kuroko",'nozomi',"mizore"]
for guest in guests :
    if guest=="misaka":
        print(f'Sorrry,{guest} is busy right now.')
    else:
        print(f'welcome,{guest}!')
print('\nNow everyone is here!')

#2.检验列表非空
requested_toppings=[]
while True:
    topping=input("请逐个输入你需要添加的topping:\n(输入'q'结束)\n").strip()
    if topping=='q':
        break
    else:
        requested_toppings.append(topping)
    

if requested_toppings:
    for topping in requested_toppings:
        print(f"Adding {topping}")
    print('\nFinish your pizza')
else:
    print('\nAre you sure you want a plain pizza?')
#返回Flase的各种情况：
#数值0 空值None
#单/双引号空字符串（‘’/“ ”）
#空列表 空元组 空字典