51.#在圆周率中查找生日
def 查找生日(filename="pi_million.txt", birthday="20061230"):
    print(f"正在文件中寻找你的生日 {birthday}...")
    
    # 读取生成好的圆周率文件
    with open(filename, 'r', encoding='utf-8') as f:
        pi_content = f.read()
    
    # 🌟 核心知识点：使用字符串的 find() 方法查找子串
    position = pi_content.find(birthday)
    
    if position != -1:
        # 因为 pi_content[0] 是 '3'，pi_content[1] 是 '.'
        # 所以小数点后第 1 位，索引是 2
        # 所以位置公式是：索引位置 - 2 + 1 = 索引位置 - 1
        小数点后第几位 = position - 1
        print(f"🎉 找到了！你的生日 {birthday} 出现在小数点后第 {小数点后第几位} 位！")
    else:
        print(f"😢 抱歉，前100万位里没有找到 {birthday} 这个数字串。")

# 测试运行
查找生日(birthday="1230")