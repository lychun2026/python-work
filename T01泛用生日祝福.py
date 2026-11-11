# Deepseek 2026.8.20
import time
import os

def 生日祝福(name,age,relationship,
         祝福语1,
         祝福语2):
    
# ======================== 🎯 修改区（你只需要改这里） ========================
    NAME = name      # 改成妈妈的名字，比如 "张美丽"
    AGE = age        # 妈妈永远的年龄 😄
    RELATIONSHIP=relationship       
    DRAW_SPEED = 0.07      # 每行绘制延迟（秒），数字越大画得越慢，建议 0.03~0.08
# ============================================================================

# 启用 ANSI 颜色（Windows 10/11 自带支持）
    os.system("")

# 颜色代码（红色 + 加粗）
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    def slow_print(text, delay=0.06):
        """打字机特效"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

    def draw_wide_heart():
        """
        宽屏胖爱心 —— 专门优化过终端比例，告别细长！
        调整方法：下方 x 缩放系数 和 y 缩放系数 可改变形状
        """
    # 调整画布范围（让爱心居中）
        for y in range(14, -14, -1):
            line = ""
            for x in range(-40, 40):
            # === 形状微调区（想调形状只改这两个数字）===
                scale_x = 25.0   # 越大爱心越宽
                scale_y = 10.0   # 越大爱心越高（但建议保持比例）
            # =============================================
                a = x / scale_x
                b = y / scale_y
            # 标准心形方程
                if (a**2 + b**2 - 1)**3 - a**2 * (b**3) <= 0:
                    line += "█"   # 实心方块更饱满
                else:
                    line += " "
        # 用红色打印这一行，并加入延迟（让绘制过程可见）
            print(f"{RED}{BOLD}{line}{RESET}")
            time.sleep(DRAW_SPEED)  # 速度由你控制

# ---------- 生日庆典开始 ----------
    print("\n" * 3)

# 1. 开场气氛组
    print(f"{RED}{'🎂' * 22}{RESET}")
    slow_print(f"🌸  全世界最温柔的 {NAME} 女士，生日快乐！ 🌸")
    print(f"{RED}{'🎂' * 22}{RESET}")
    time.sleep(0.8)

# 2. 绘制红色胖爱心
    print(f"\n✨ 您的{relationship}正在为您绘制一颗特别的爱心... ✨\n")
    draw_wide_heart()

# 3. 祝福语（在爱心下方）
    print("\n" + f"{RED}❤️ " * 24 + f"{RESET}")
    slow_print(f"  {RED}{BOLD}亲爱的 {NAME}：{RESET}")
    slow_print(f"  {RED}{BOLD}愿您身体健康，笑口常开，永远年轻 {AGE} 岁！{RESET}")
    slow_print(f"  {RED}{BOLD}{祝福语1}{RESET}")
    slow_print(f"  {RED}{BOLD}{祝福语2}💖{RESET}")
    print(f"{RED}❤️ " * 24 + f"{RESET}")

# 4. 落款与结束
    print("\n")
    slow_print(f"                —— 永远爱您的{RELATIONSHIP}  ❤️", 0.08)
    print("\n")
    print(f"{RED}{'🎉🥳🎁  HAPPY BIRTHDAY  🎁🥳🎉'.center(64)}{RESET}")
    print(f"{RED}{'✨ ' * 30}{RESET}")

# 5. 留个彩蛋，让妈妈亲手关闭
    input("\n按 Enter 键关闭这个惊喜窗口... 🥰")

if __name__=="__main__":
    生日祝福("刘宇淳",18,"自己",
    祝福语1="趁着大好青春，加油追梦吧!",
    祝福语2="我相信你一定能做到的！")

