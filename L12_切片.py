#切片 刘宇淳 2026.8.24
#1.切片基础     (含前不含后)
guests_1=["misaka","kuroko",'nozomi',"mizore",'homora','modoka']
print(f"{guests_1[0:3]}\n{guests_1[0:5:2]}\n{guests_1[2:]}\n{guests_1[:-1]}")
#2.遍历切片
for guest in guests_1[0:3]:
    print(guest.title())
#3.复制列表(创建列表副本)
guests_2=guests_1[:]
guests_1.append('lralra')
guests_2.append('mori')
print(f'{guests_1},\n{guests_2}')
