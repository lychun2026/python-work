#Deepseek 2026.9.22
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self._odometer = 0  # 内部真实存储的变量改用 _odometer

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
            self._odometer = mileage
        else:
            print("You can't roll back an odometer! (禁止调低里程表！)")

    def increment_odometer(self, miles):
        if miles >= 0:
            self._odometer += miles
        else:
            print("You can't roll back an odometer!")

# ================= 测试代码 =================
if __name__=='__main__':
    my_new_car = Car('audi', 'a4', '2024')
    print(my_new_car.get_descriptive_name())

# 1. 直接修改（会触发 @odometer.setter）
    my_new_car.odometer = 23
    print(my_new_car.odometer)  # 输出 23

# 2. 尝试非法修改（调低）
    my_new_car.odometer = 10  # 触发 setter，打印“You can't roll back an odometer!”
    print(my_new_car.odometer)  # 依然是 23

# 3. 尝试调高
    my_new_car.odometer = 88  # 合法，修改成功
    print(my_new_car.odometer)  # 输出 88

# 4. 尝试你原来的最后两行
    my_new_car.odometer = 2  # 触发 setter，禁止！里程表依然是 88
    print(my_new_car.odometer)  # 输出 88