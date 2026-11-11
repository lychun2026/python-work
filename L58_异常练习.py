58#刘宇淳 2026.10.14
print("输入几个数，我可以把它们相加\n(按'e'结束输入，按'q'退出程序,按'h'查看历史记录)")
nums=[]
history=[]
while True:
        num_str=input('：').strip()
        
        if num_str.lower()=='q':
            break
        if num_str.lower()=='e':
            if len(nums)==0:
                  print('您似乎未输入任何数字...')
            else:
                total_flo=sum(nums)
                total=int(total_flo) if total_flo.is_integer() else total_flo
                print(f"计算完毕，这{len(nums)}个数字之和为{total}")
                history.append(total)
                nums.clear()
            continue

        if num_str.lower()=='h':
            if len(history)==0:
                 print('现在还未有任何历史记录...')
            else:
                print(f'历史记录:\n{history}')
            continue

        try:
            nums.append(float(num_str))
        except ValueError:
            print('请输入数字或"e"/"q"/"h"!')

print('感谢使用！')