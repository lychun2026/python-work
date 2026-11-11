47.#刘宇淳 2026.9.29
import time
from random import randint
class Die:
    """
    一次模拟骰子的尝试
    可输入面数定制你的骰子"""
    def __init__(self,sides=6):
        self.sides=sides

    def roll_die(self):
        print(randint(1,self.sides))

    def multiple_roll(self,times):
        """多次投骰，请输入投掷次数"""
        counts=[]
        print("开始投掷：")
        while len(counts)<times:
            result=randint(1,self.sides)
            counts.append(result)
            print(f"第{len(counts)}投： {result}")
            time.sleep(5/times)
        print(f"投骰{times}次完毕！统计点数总和为{sum(counts)}")



        


