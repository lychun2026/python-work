#刘宇淳 2026.9.22
class Car:
    """一次模拟汽车的简单尝试"""

    def __init__(self,make,model,year):
        """初始化描述汽车的属性"""
        self.make=make
        self.model=model
        self.year=year
        self.odometer=0

    def get_descriptive_name(self):
        """返回格式规范的描述性信息"""
        long_name=f'{self.year} {self.make} {self.model}'
        return long_name.title()

    def read_odometer(self):
        """打印一条指出汽车行驶里程的信息"""
        print(f'This car has {self.odometer} miles on it.')

    def update_odometer(self,mileage):
        """将里程表读数设置为指定的值
        禁止将里程表读数往回调"""
        if mileage >= self.odometer:
            self.odometer=mileage 
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self,miles):
        """让里程表读数增加指定的量"""
        if miles>=0:
            self.odometer+=miles
        else:
            print("You can't roll back an odometer!")

my_new_car=Car('audi','a4','2024')
print(my_new_car.get_descriptive_name())
1.#直接修改属性的值
my_new_car.odometer=23
my_new_car.read_odometer()
2.#通过方法修改属性的值
my_new_car.update_odometer(88)
my_new_car.read_odometer()
my_new_car.update_odometer(75)
3.#通过方法让属性的值递增
my_new_car.increment_odometer(120)
my_new_car.read_odometer()
my_new_car.odometer=2
my_new_car.read_odometer()