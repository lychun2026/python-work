27.#使用While循环处理列表和字典 2026.9.2 刘宇淳
1.#在列表之间移动元素
uncomfirmed_users=['david','mike','lucy','lucy','sonetto']
comfirmed_users=[]
while uncomfirmed_users:
    current_user=uncomfirmed_users.pop()
    print(f'Verifying user:{current_user.title()}')
    comfirmed_users.append(current_user)
while 'lucy' in comfirmed_users:
    comfirmed_users.remove('lucy')

print(f'Here are newly comfirmed users:\n{','.join(comfirmed_users).title()}')

