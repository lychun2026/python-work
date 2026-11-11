# 47. 骰子模拟与数据分析 Deepseek 2026.10.02
import time
from random import choices, randint
from collections import Counter

class Die:
    """
    模拟一个骰子。
    可输入面数定制你的骰子。
    """
    def __init__(self, sides=6):
        if sides < 1:
            raise ValueError("骰子面数必须大于0！")
        self.sides = sides
        self._history = []  # 内部记录所有的投掷结果

    def roll_die(self):
        """投掷一次，返回点数（不打印）"""
        result = randint(1, self.sides)
        self._history.append(result)
        return result

    def multiple_roll(self, times):
        """多次投掷，返回结果列表（含终端显示）"""
        if times <= 0:
            print("❌ 投掷次数必须大于0！")
            return []
        
        # 🌟 进阶技巧：random.choices 可以一次性生成多个随机数，速度极快！
        results = choices(range(1, self.sides + 1), k=times)
        self._history.extend(results)  # 记录到历史数据中
        
        print(f"🎲 开始连续投掷 {times} 次 {self.sides} 面骰子...")
        
        # 只有次数较少时，才展示每一投的动画效果，避免刷屏
        if times <= 20:
            for i, res in enumerate(results, 1):
                print(f"第 {i} 投： {res}")
                time.sleep(0.05) 
        else:
            print("(投掷次数较多，已省略逐条打印...)")

        print(f"✅ 投掷完毕！统计点数总和为 {sum(results)}，平均点数为 {sum(results)/times:.2f}")
        return results

    def show_stats(self):
        """📊 统计并展示历史投掷中各个点数出现的频率"""
        if not self._history:
            print("当前还没有投掷记录哦！")
            return
        
        counter = Counter(self._history)
        total = len(self._history)
        
        print("\n" + "="*30)
        print("📊 骰子历史投掷数据分析报告")
        print(f"总投掷次数: {total} 次")
        print("-" * 30)
        
        for num in range(1, self.sides + 1):
            count = counter.get(num, 0)  # 获取该点数出现的次数，没有则默认0
            percentage = (count / total) * 100
            print(f"点数 {num}: 出现 {count} 次 (占比 {percentage:.1f}%)")
        print("="*30)

# ================= 测试代码 =================
my_die = Die(sides=6)  # 创建一个6面骰子

# 1. 投掷 10 次，并获取结果
results = my_die.multiple_roll(1000)  

# 2. 计算最短/最长投掷点数（类似你上一题的需求）
print(f"\n💡 本次投掷的最小点数: {min(results)}")
print(f"💡 本次投掷的最大点数: {max(results)}")

# 3. 查看总体数据统计
my_die.show_stats()