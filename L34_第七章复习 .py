34.#第七章复习 刘宇淳 2026.9.5
print('Kuroko had come last week.')
assigned_guests=["misaka","kuroko",'nozomi','kuroko',"mizore",'kuroko']
visited_guests=[]
while assigned_guests:
    v_guest=assigned_guests.pop()
    if v_guest=='kuroko':
        print('Sorry,Kuroko,please come next week.')
        while 'kuroko' in assigned_guests:
            assigned_guests.remove('kuroko')
    else:    
        print(f'Welcome,{v_guest.title()}!')
        visited_guests.append(v_guest)

print(f"The following are guests who has visited:\n{',' .join(visited_guests).title()}")
