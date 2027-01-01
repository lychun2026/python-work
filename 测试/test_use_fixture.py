#2027.1.1 夹具

import pytest
from survey import AnonymousSurvey

@pytest.fixture
def language_survey():
    """一个可供所有测试函数使用的AnonmousSurvey实例"""
    question = "What language did you frist learn?"
    language_survey=AnonymousSurvey(question)
    return language_survey

def test_store_single_question(language_survey):
    language_survey.store_response("English")
    assert "English" in language_survey.responses

def test_store_three_questions(language_survey):
    responses = ["English","Janpanese","Chinese"]
    for i in responses:
        language_survey.store_response(i)
    for j in responses:
        assert j in language_survey.responses