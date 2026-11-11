#小拓展之创建列表副本的N种方法
current_guests=["Misaka","kuroko",'nozomi',"Mizore",'vertin']
1.#列表推导式
# （数据量小，占内存）
c_g_lower=[copy.lower() for copy in current_guests]

2.#map()迭代器
#（数据量大，一次性）
c_g_lower=map(str.lower,current_guests)
#print(c_g_lower)X！
#不能直接打印，需要for循环和list()函数

3.#集合
# （去重且查询更快）
c_g_lower = {name.lower() for name in current_guests}   

