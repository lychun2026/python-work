#if列表练习17 刘宇淳 2026.8.28
1.
current_guests=["Misaka","kuroko",'nozomi',"Mizore",'vertin']
new_guests=['sonetto','Vertin','Toothfairy','mizore','Apple']
c_g=[copy.lower() for copy in current_guests]
for guest in new_guests:
    if guest.lower() in c_g:
        print(f'{guest.title()} has come!')
    else:
        print(f'Welcome,{guest.title()}')

2.
num=list(range(1,10))
for number in num:
    if number==1:
        xun='1st'
    elif number==2:
        xun='2nd'
    elif number==3:
        xun='3rd'
    else:
        xun=f'{number}th'    
    print(xun)
    

    