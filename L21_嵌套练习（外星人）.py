#根据数字整除生成不同的alien
aliens=[]
for alien_number in range(1,31):
    if alien_number%5==0:
            alien={'colour':'red',
                   'points':15,
                   'speed':'fast'}    
    elif alien_number%3==0:
        alien={'colour':'yellow',
               'points':10,
               'speed':'medium'}
    elif alien_number%2==0 :
        alien={'colour':'green',
               'points':5,
               'speed':'slow'}
    else:
        alien={'colour':"black",
               'points':range(10,16),
               'speed':'change'}
    aliens.append(alien)
for a in aliens:
    print(a)