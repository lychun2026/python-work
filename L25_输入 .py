25.#输入 刘宇淳 2026.8.30
prompt='If you share your name,we can personalize the message for you.'
prompt+="\nWhat's your name?: "
name=input(prompt)
print(f'Hello,{name}!')
age=int(input('How old are you?: '))
if age >=18:
    print('You are old enough to vote!')
else:
    print('young child~you come the wrong place~')