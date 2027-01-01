from survey import AnonymousSurvey

def test_store_single_response():
    """测试单个答案会被妥善地存储"""
    question = "What language did you first learn?"
    laguage_survey = AnonymousSurvey(question)
    response = "English"
    laguage_survey.store_response(response)
    assert "English" in laguage_survey.responses