47.#导入类
from car import Car
my_new_car=Car('audi','a4',2024)
print(my_new_car.get_descriptive_name())

my_new_car.odometer_reading=23
my_new_car.read_odometer()

from car import ElectricCar

my_leaf=ElectricCar('nissan','leaf','2024')
print(my_leaf.get_descriptive_name)
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()

#其他导入类的方法
1.#import car
#my_leaf=car.ElectricCar()
2.#from car import Car,ElectricCar
# my_car=Car()
3.#from car import *

