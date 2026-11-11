55#刘宇淳 2026.10.13
print("Give me two numbers,and I'ii divide them.\n(Enter 'q' to quit)")

while True:
    f=input('Frist_number:')
    if f=='q':
        break
    s=input('Second_number')
    if s=='q':
        break

    try:
        answer=int(f)/int(s)
    except ZeroDivisionError:
        print('You can not divide by zero!')
    else:
        print(f'结果是{answer:.2f}')
