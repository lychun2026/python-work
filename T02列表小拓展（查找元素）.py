#小拓展之查找列表元素
guests=["misaka","kuroko",'nozomi',"mizore"]
pos=guests.index("kuroko")
print(pos)
#检查元素是否在列表内
element = "sonetto"
if element in guests:
    pos = guests.index(element)
    print(f"找到了，位置在 {pos}")
else:
    print(f"列表里没有{element}这个元素哦！")
#查找元素全部位置————列表推导式
guests.append('nozomi')
target="nozomi"
positions=[i for i, name in enumerate(guests) if name==target]
print(positions)
#新手菜谱式
guests.insert(0,'mizore')
goal="mizore"
location=[]
for i in range(len(guests)):
    if guests[i]==goal:
        location.append(i)
print(location)