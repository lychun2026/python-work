# 生成100万位圆周率
import sys
from mpmath import mp

# 🌟 关键修复：解除 Python 默认的数字转字符串位数限制！
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

def 生成圆周率(filename="pi_million.txt", digits=1000000):
    print(f"正在计算圆周率小数点后 {digits} 位，请耐心等待...")
    
    # 设置精确度（这里指的是小数位数）
    mp.dps = digits + 1
    
    # 获取圆周率并转为字符串
    # 结果类似于 "3.1415926535..."
    pi_str = str(mp.pi)
    
    # 写入文本文件
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(pi_str)
    
    print(f"✅ 生成完毕！文件已保存为 {filename}")
    print(f"文件大小约为: {len(pi_str) / 1024 / 1024:.2f} MB")
    return pi_str

# 测试运行
生成圆周率()

# 在圆周率中寻找生日
def 查找生日(filename="pi_million.txt", birthday="20060915"):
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

# 测试运行（记得把 20060915 换成你自己的生日，格式一般是年月日）
查找生日(birthday="20060915")