36.#返回值 2026.9.5 刘宇淳
#⭐可选参数放最后，空字符串if/while判断为False
def get_former_name(first_name,last_name,middle_name=''):
    """返回标准格式的姓名(请先输入你的First name和Last name)"""
    if middle_name:
        full_name=f"{first_name} {middle_name} {last_name}"
    else:
        full_name=f'{first_name} {last_name}'
    return full_name.title()        #返回字符串

magician=get_former_name('liu','yuchun','sontto')
#return使函数不仅可以执行操作，而且可以产生可被存储和使用的值
print(magician)


def 定制衣服收集数据(胸围,腰围,臀围,头围=None):   #None做占位值，触发if的False判断
    """收集身体数据"""
    三围={"胸围":胸围,'腰围':腰围,'臀围':臀围,'头围':头围}
    if 头围:                         #输入头围就显示输入值，没输入就打印“暂无数据”（默认没输入）
        三围['头围']=头围
    else:
        三围['头围']='暂无数据'
    return 三围

客户数据=定制衣服收集数据(臀围=90,头围=60,胸围=80,腰围=70)  #使用关键字可乱序输入，否则需按序输入
print(客户数据)

def collect_data(xiong,yao,tun,tou=''):
    "收集身体数据，请依次输入胸围，腰围，臀围。（按需输入头围）"
    data={'x':xiong,"y":yao,'tu':tun,'to':tou or "暂无数据"}
    return data     #返回字典

customer=collect_data(110,60,80)
print(customer)

