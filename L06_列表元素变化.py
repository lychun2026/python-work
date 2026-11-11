# 刘宇淳 2026.8.19
completed=['拆线','学易班','学python','写日记']
completed[3]='发呆'    #改变指定位置的元素
completed.append('写日记')          #在列表末尾添加元素
completed.insert(0,'等消息')        #在指定位置插入元素
first_task=completed.pop(0)         #删除列表元素并暂存显示
last_task=completed.pop()           #未指定位置默认删最后一个
del completed[0]        #直接删除
print(completed)
message=f'The first task I have done is {first_task},and the last one is {last_task}'
print(message)