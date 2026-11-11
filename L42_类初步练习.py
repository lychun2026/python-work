42.#刘宇淳 2026.9.18
class Restaurant:
    """一次模拟餐馆的简单尝试"""
    Chinese_menue=["rice","dumplings","tea"]
    American_menue=["humberger","chips","cola"]
    European_menue=["bread","beaf","milk"]
    def __init__(self,name,type):
        self.name=name
        self.type=type

    def introduce_rst(self):
        """介绍餐馆名称和类型"""
        article="an" if self.type[0].lower() in 'aeiou' else "a"
        print(f"\nThe {self.name} is {article} {self.type} restaurant.")

    def show_dishes(self):
        """展示不同类型餐馆的菜单"""
        if self.type=="Chinese":
            menue=self.Chinese_menue
        elif self.type=="American":
            menue=self.American_menue
        elif self.type=="European":
            menue=self.European_menue
        print(f"\nHere is the menue of {self.name}:")
        for meal in menue:
            print(meal)

rst_1=Restaurant('Causal_Time','European')
rst_2=Restaurant('Happy_Reunion',"Chinese")
rst_3=Restaurant("Fast_Full","American")
rst_1.introduce_rst()
rst_2.introduce_rst()
rst_3.introduce_rst()
rst_2.show_dishes()
rst_3.show_dishes()
rst_1.show_dishes()