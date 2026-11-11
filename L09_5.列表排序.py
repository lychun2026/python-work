# 刘宇淳 2026.8.21
guest=["misaka","kuroko",'nozomi',"mizore"]
guest.sort(reverse=True)        #变反
print(guest)            #输出反
print(sorted(guest))    #输出正
guest.reverse()         #反反得正
print(guest,len(guest))     #输出正
#今日所学：
#变量.sort()[永久改变】，传递参数 reverse=True,sorted（列表）【暂时改变】,len(列表)