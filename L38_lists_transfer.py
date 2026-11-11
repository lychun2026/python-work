38.#函数与列表 刘宇淳 2026.9.9
1.#传递列表
def greet_users(names):
    for name in names:
        print(f'Hello,{name.title()}!')
if __name__=="__main__":
    guests=["misaka","kuroko",'nozomi',"mizore"]
    greet_users(guests)

def print_models(unprinted_models,completed_models):
    while unprinted_models:
        c_p=unprinted_models.pop()
        print(f'printing {c_p}')
        completed_models.append(c_p)

def show_completed_models(completed_models):
    print(f'\nThe following are models completed:\n{",".join(completed_models)}')
if __name__=="__main__":
    unprinted_models=['python','RDKit','TDC']
    completed_moddels=[]
    print_models(unprinted_models,completed_moddels)
    show_completed_models(completed_moddels)
