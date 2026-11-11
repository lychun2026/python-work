#19.字典2 刘宇淳 2026.8.29
language= {
    'liu':'python',
    'mike':'C++',
    'Tom':'Linux',
    'Helen':'python',
    'David':'bash'
    }
print(f"Mike's favorite language is {language['mike']}.")

1.#使用get()来访问值 
print(language.get('sarah','No name assigned.'))
                            #↑找不到值时的默认输出?
print(language.get('liu'))
2.#遍历字典
for key,value in language.items():          #不加.items()默认输出值————不带键
    print(f'\n{key.title()}:\n{value}')

3.#"区别对待"字典中的键值对
frinds=['liu','Helen','mike','sonetto','vertin']
for name in frinds:
    print(f'Hi,{name.title()}!')
    if name in language.keys():
        print(f"\t{name.title()},I know you love {language[name]}!")
    else:
        print(f"\t{name.title()},haven't you took the poll?")

4.#按顺序打印字典
print(sorted(language.items()))    #默认排键，可使用values()/items()————排的键
#不改变字典原有顺序
5.#集合   不同于字典，用来存放不重复的值————其他与字典相似，使用键值对
print(f"Here are all the languages mentioned:\n{set(language.values())}")
#可以用花括号直接创建集合