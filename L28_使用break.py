28.#使用break 2026.8.31
print("请逐一回忆您去过的城市：\n（输入‘结束’完成回忆）")
cities=[]
while True:
    city=input(f'{len(cities)+1}.').strip()
    if city=='结束':
        break
    cities.append(city)
if cities:
    print(f"回忆完毕，为您总结如下：\n{','.join(cities)}")
else:
    print('您似乎未去过任何城市...')
        
        
