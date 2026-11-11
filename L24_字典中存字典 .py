24.#字典中存字典 刘宇淳 2026.8.30
aliens={'alien_1':{'colour':'green','speed':"slow",'points':5},
        'alien_2':{'colour':'yellow','speed':'medium','points':10},
        'alien_3':{'colour':'red','speed':'fast','points':15}}
for alien_type,info in aliens.items():
    print(f'alien_type:{alien_type}',
          f'\ncolour:{info['colour']}',
          f'\nspeed:{info['speed']}',
          f'\npoints:{info['points']}\n')
