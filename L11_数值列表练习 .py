#数值列表练习.11 刘宇淳 2026.8.23
num=list(range(1,1000001))
print(min(num),max(num),sum(num))
#for 循环，4行
num_3=[]
for value in range(3,31):
    if value%3==0:
        num_3.append(value)
print(num_3)
#列表推导式 1行
num_5=[shu for shu in range(0,31) if shu%5==0]
print(num_5)
li_fang=[li**3 for li in range(1,5)]
print(li_fang)
#for 循环打印（逐条打印）
zhi_3=[]
for zhi in range(1,5):
    zhi_3.append(zhi**3)
for zzz in zhi_3:
    print(zzz)