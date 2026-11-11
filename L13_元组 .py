#元组 刘宇淳 2026.8.25
print('Here is the old menue:')
menue=('noodles','rice','egg','bread','soup')
for meal in menue:
    print(meal)
print("Here is the new menue:")
menue=('noodles','rice','milk','dumpling','soup')
for meal in menue:
    print(meal)
menue[0]='bread'