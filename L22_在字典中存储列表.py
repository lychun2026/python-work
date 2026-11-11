21.#在字典中存储列表
pizza={'crust':'thick',
       'toppings':['mushroom','extra cheese','saucsge']}
print(f'You ordered a {pizza["crust"]}-crust pizza'
      '\nwith the following toppings:')
for topping in pizza['toppings']:
    print(topping)
    

