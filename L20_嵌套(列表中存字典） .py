20.#嵌套 刘宇淳 2026.8.29
aliens=[]
for alien_number in range(0,30):        #批量⭐
    new_alien={'colour':'green',
               'points':'5',
               'speed':'slow'
               }
    aliens.append(new_alien)

for alien in aliens[:5]:
    print(alien)
print("...")
print(f'\nThe total number of aliens is {len(aliens)}')

