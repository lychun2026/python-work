#elif多条件语句 刘宇淳 2026.8.27
age=int(input('Your age:'))
if age<=5:
    price=0
elif age<=18:
    price=20
elif age<60:
    price=30
else:
    price=10
print(f'your adimission cost is {price}$')
#age=int(input('Your age:'))