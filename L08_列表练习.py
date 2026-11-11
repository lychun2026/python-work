# 刘宇淳 2026.8.21
#1.pop(位置【为空则删除最后一个元素】)与append(元素)
guest_name=["misaka","kuroko",'nozomi',"mizore"]
print(guest_name.pop(1),"无法赴宴")
new_guest="sonnet"
print("另外邀请",new_guest)
guest_name.append(new_guest)
print(f"最终决定：诚挚邀请———\n{guest_name}!")
#2.insert(位置，元素)与len(列表)
guest_name.insert(0,"regulus")
guest_name.append("vertin")
guest_name.insert(len(guest_name)//2,"toothfiary")
print("等等，我又找到了更大的餐桌，所以，重新调整的名单如下：",
      f'\n{guest_name}',
      f"\n一共{len(guest_name)}位嘉宾!")
print("抱歉",guest_name.pop())
print("抱歉",guest_name.pop())
print("抱歉",guest_name.pop())
print("抱歉",guest_name.pop())
print("抱歉",guest_name.pop())
print("只有",guest_name,"可以参加")
#3.del 列表【位置】
del guest_name[0]
print(guest_name)
#4.remove(元素)
guest_name.remove('misaka')
print(guest_name)
