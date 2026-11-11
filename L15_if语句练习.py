#if语句练习
#1.外星人颜色
import random 
alien_colour=['green','yellow','red']
defeated=alien_colour[random.randint(0,2)]
if defeated=='green':
    point=5
elif defeated=='yellow':
    point=10
elif defeated=='red':
    point=15
print(f"You defeated a {defeated} alien!\nWIN {point} points!")

#2.人生不同阶段
age=int(input('请输入你的年龄：'))
if age<0 or age>150:
    print("年龄输入错误！")
    pharse="逗比"
elif  age<2:
    pharse="婴儿"
elif age<4:
    pharse='幼儿'
elif age<13:
    pharse='儿童'
elif age<18:
    pharse='少年'
elif age<65:
    pharse='中青年人'
elif age<150:
    pharse='老年人'
print(f'你是{pharse}。')
