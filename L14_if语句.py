#if语句 刘宇淳 2026.8.27
#1.条件测试遍历列表（“区别对待”）
cars=["audi",'bwm','subaru','tpyota']
for car in cars:
    if car!="bwm":
        print(car.title())
    else:
        print(car.upper())
#2.判断字符串是否相等（==或！=，可使用upper/Lower函数）
car='bwm'
print('Is car!="bwm"?I can predict Flase.')  
print(car!="bwm")       #输出False
#3.比较数字大小并输出结果
age=88
if 18<=age<=40:
    print("Congarulations!You can entre the game.")
else:
    print('sorry,your age is not allowed.')
#4.判断字符串/变量/数字 是否在列表/元组内（in/not in）
if 'bwm' in cars:
    print("rich man~")
else:
    print('poor thing...')

if 'audi' not in cars:
    print("ok.")