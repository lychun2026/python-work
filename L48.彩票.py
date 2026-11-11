48.#刘宇淳 2026.10.01

from random import randint
ticket_parts=('a','e','g','b','x',
                76,9,34,1,63,2,4,6)
    
def 生成彩票():
    ticket_win=[]
    while True:
        ticket_win.append(ticket_parts[randint(0,12)])
        if len(ticket_win)==4:
            break
    print(f"If your ticket reads:\n{ticket_win},\nthen congratulations! You won the lottery!")
    return ticket_win

def 抽奖():
    ticket_win=生成彩票()
    my_ticket=[]
    count=0
    while True:
        while len(my_ticket)<4:
            my_ticket.append(ticket_parts[randint(0,12)])
        if my_ticket==ticket_win:
            print(f"恭喜中奖!本次中奖花费了{count+1}抽")
            break
        else:
            count+=1
            my_ticket.clear()
抽奖()
