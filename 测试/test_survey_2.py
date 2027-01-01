from survey import AnonymousSurvey

def test_store_three_response():
    """测试单个答案会被妥善地存储"""
    question = "What language did you first learn?"
    laguage_survey = AnonymousSurvey(question)
    response = ["English", "Chinese", 'Janpanese']
    for i in response:
        laguage_survey.store_response(i)
    for j in response:
        assert j in laguage_survey.responses