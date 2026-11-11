45.#刘宇淳 2026.9.26
1.#创建父类
class Vehicle:
    """交通工具父类"""
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
        self._odometer=0

    def update_odometer(self,mileage):
        """更新里程,将其升到指定数值"""
        if mileage<self._odometer:
            print("禁止回调里程读数！")
            return False
        self._odometer=mileage
        return True

    def increment_odometer(self,miles):
        if miles<0:
            print("禁止回调里程！")
            return False
        self._odometer+=miles
        return True
        
    def car_profile(self):
        """打印一条介绍交通工具的消息"""
        print(f"It is a {self.year} {self.model} {self.make}.")
2.#创建组合
class Gas:
    """油量组合"""
    def __init__(self,volumn=120):
        self.gas=volumn

    def show_gas(self):
        """打印一条汽车油量消息"""
        print(f"This car's gas volumn is {self.gas} L")

    def get_range(self):
        """打印一条消息，指出油量的续航里程"""
        range=self.gas/120*100
        print(f'This car can run {range} miles on {self.gas} L.')

    def fill_gas(self):
        """加满油"""
        self.gas=120
        print("油已加满！")

3.#创建子类，继承父类属性与方法并使用组合      
class Car(Vehicle):
    """燃油车"""
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.gas=Gas()    #在子类的特殊属性中使用组合

    def update_odometer(self, mileage):
        old_odometer=self._odometer
        
        ok=super().update_odometer(mileage)
        if not ok:
            return False
        
        distance=mileage-old_odometer
        if self.gas.gas<distance:
            print('油量不足！')
            return False
        else:
            self.gas.gas-=distance
            return True

    def increment_odometer(self, miles):
        if self.gas.gas<miles:
            print("油量不足！")
            return False
        self.gas.gas-=miles
        return True

if __name__=='__main__':
    my_car=Car('Bwm','a4',"2025")
    my_car.car_profile()
    my_car.gas.show_gas()
    my_car.gas.get_range()
    my_car.update_odometer(60)
    my_car.gas.show_gas()
    my_car.update_odometer(200)
    my_car.update_odometer(150)
    my_car.gas.fill_gas()
    my_car.increment_odometer(20)
    my_car.gas.show_gas()
    my_car.gas.get_range()