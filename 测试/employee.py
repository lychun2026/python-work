class Employee:
    def __init__(self,name,gender,Raise = 5000):
        """设定姓名、性别与年薪初始值"""
        self.name=name
        self.gender=gender
        self.Rraise=Raise

    def give_raise(self, increase = 3000):
        """增加年薪，默认增加值为3000"""
        self.Rraise += increase

    def show_raise(self):
        """显示年薪"""
        print(f"{self.name} 的年薪为 {self.Rraise}")