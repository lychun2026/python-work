import pytest
from employee import Employee

@pytest.fixture
def xiao_ming():
    """一个名为‘小明’的测试实例"""
    xiao_ming = Employee('xiao_ming',"male")
    return xiao_ming

def test_give_defalt_raise(xiao_ming):
    """测试增加默认值的年薪"""
    xiao_ming.give_raise()
    assert xiao_ming.Raise == 8000

def test_give_custom_raise(xiao_ming):
    """测试增加指定值的年薪"""
    xiao_ming.give_raise(4000)
    assert xiao_ming.Raise == 9000
