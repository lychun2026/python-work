class AnonymousSurvey:
    """收集匿名调查问卷的答案"""
    def __init__(self, question):
        """存储一个问题，并为存储答案做准备"""
        self.question=question
        self.responses=[]

    def show_question(self):
        """显示问题"""
        print(self.question)

    def store_response(self,new_response):
        """存储单个回答"""
        self.responses.append(new_response)

    def show_results(self):
        """显示结果"""
        print("Survey results:")
        for re in self.responses:
            print(f"- {re}")
