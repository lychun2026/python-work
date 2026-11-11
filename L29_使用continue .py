29.#使用continue 2026.8.31 刘宇淳
count=0
while count<10:
    count+=1
    if count%2==0:
        continue        #返回while循环开头，不再执行下面的步骤
    print(count)
