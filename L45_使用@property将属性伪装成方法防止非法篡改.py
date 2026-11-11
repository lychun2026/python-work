#2026.9.22 刘宇淳
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self._odometer = 0  # 内部真实存储的变量改用 _odometer
        self._gas=120
        self.MIN_GAS=10

    # ========== 接管 gas 的读取 ==========
    @property
    def gas(self):
        return self._gas

    # ========== 接管 gas 的赋值，只要油量改变就自动检查 ==========
    @gas.setter
    def gas(self, value):
        self._gas = value
        # 每次修改油量，都自动触发检查！
        if self._gas <= self.MIN_GAS:
            print(f"⚠️ 警告：油量不足！当前仅剩 {self._gas}L，请及时加油！")

    def get_descriptive_name(self):
        return f'{self.year} {self.make} {self.model}'.title()

    # ========== 用 @property 接管 odometer 的读取 ==========
    @property
    def odometer(self):
        """读取里程表"""
        return self._odometer

    # ========== 用 @odometer.setter 接管 odometer 的赋值 ==========
    @odometer.setter
    def odometer(self, mileage):
        """当试图修改 odometer 时，自动触发这个方法"""
        if mileage >= self._odometer:
            self.gas-=mileage-self.odometer
            self._odometer = mileage
        else:
            print("You can't roll back an odometer! (禁止调低里程表！)")

    def increment_odometer(self, miles):
        "增加里程并减少相应的油量(带任务前预判)"
        if miles < 0:
            print("You can't roll back an odometer!")
            return

        # 任务前置检查：当前油量是否足够跑这么远？
        if self.gas < miles:
            print(f"❌ 油量不足！当前油量 {self.gas}L，无法行驶 {miles} 英里。请先加油！")
        else:
            self._odometer += miles
            self.gas -= miles
            
    def gas_reading(self):
        """打印一条油量剩余量的消息"""
        print(f"This car has {self.gas}L gas left.")

    def fill_gas(self):
        """加满油"""
        self.gas=120
        print("油已加满！")

my_car = Car('BWM', 'a4', "2025")
my_car.increment_odometer(50)  # 油量 120 -> 70
my_car.odometer = 100          # 油量 70 -> 20 (不会报警)
my_car.gas_reading()           # 输出 20L
my_car.increment_odometer(15)  # 油量 20 <25，触发 @gas.setter，自动报警！
my_car._odometer=-1
print(f'{my_car.odometer}')