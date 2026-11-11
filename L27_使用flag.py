27.#使用flag 2026.8.31
active=True
while active:
    message=input('输入：')

    if message=='quit':
        active=False
        print('goodbye')
    else:
        print(message)
    