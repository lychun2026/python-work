31.#电影检票（进阶版） 2026.8.31 刘宇淳
print("请输入您的年龄，以便查询您的电影票价\n(输入'quit'以结束询问)")
while True:
    age_str=input(':').strip()
    if age_str=='quit':
            print('感谢使用，再见！')
            break
    try:
        age=int(age_str)
    except:
        print('输入无效！请输入纯数字')
        continue
        #检验是否为数字
    if age>120 or age <0:
        print('请输入合理范围内的数字（0~120）')
        continue
            #检验年龄合理性
    #退出程序
    elif age<3:
        prize=0
    elif age<12:
        prize=20
    else:
        prize=35
    print(f'您所需的票价为{prize}￥')