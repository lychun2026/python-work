players={'chun':['sonetto'],
         'qing':['斯奈德','未锈铠','sunday'],
         'luo':['vertin','程和光']}
for name,roles in players.items():
    if len(roles)==1:
        print(f'{name.title()}最喜欢的角色是{roles[0].title()}')
    else:
        print(f'{name.title()}喜欢的角色有：')
        for role in roles:
            print(f'\t{role.title()}')