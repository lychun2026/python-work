49.#Deepseek 2026.10.2
from random import choice

ticket_parts = ('a', 'e', 'g', 'b', 'x', 76, 9, 34, 1, 63, 2, 4, 6)

def 生成彩票():
    """随机生成4位中奖号码"""
    # 使用 random.choice 从元组中直接随机挑选元素，替代繁琐的 randint 索引
    return [choice(ticket_parts) for _ in range(4)]

def 抽奖():
    """进行一次抽奖模拟，返回花费的抽奖次数"""
    ticket_win = 生成彩票()
    count = 0
    
    while True:
        # 生成我的彩票
        my_ticket = [choice(ticket_parts) for _ in range(4)]
        count += 1  # 抽了一次，计数加一
        
        if my_ticket == ticket_win:
            # 如果中奖，把次数返回给调用者
            return count

def 彩票分析(模拟次数):
    """分析多次抽奖的统计数据"""
    results = []
    print(f"正在进行 {模拟次数} 次中奖模拟，请稍候...")
    
    # 循环调用抽奖函数
    for i in range(模拟次数):
        results.append(抽奖())
    
    # 计算统计数据
    平均次数 = sum(results) / len(results)
    最少次数 = min(results)
    最多次数 = max(results)
    
    # 打印结果
    print("=" * 30)
    print(f"📊 彩票分析报告（共模拟{模拟次数}次）")
    print(f"平均抽奖次数: {平均次数:.2f} 次")
    print(f"最少抽奖次数: {最少次数} 次")
    print(f"最多抽奖次数: {最多次数} 次")
    print("=" * 30)

# 运行测试：模拟 100 次中奖过程
print(生成彩票())
print(f"本次抽奖花费了{抽奖()}抽")
彩票分析(1000)