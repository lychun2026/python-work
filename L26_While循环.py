25.#While循环 2026.8.31

2.#何时停止
print('这是个“反弹”游戏，试着对我说些什么吧：\n(输入“退出”结束游戏)')
message=input('输入：')
while message!='退出':
    print(f'\t{message}')
    message=input('\n再来一次吧:')
print('谢谢游玩！')
#改进版
#print('这是个“反弹”游戏，试着对我说些什么吧：\n(输入“退出”结束游戏)')
#while true:
   # message=input('输入：')
   # if message=='退出':
    #    print('谢谢游玩！')
    #   break
   # print(f'\n{message}')    
