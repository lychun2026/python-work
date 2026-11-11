from name_function import get_formatted_name

def test_first_last_name():
    """能够正确处理像Liu Yuchun这样的姓名吗？"""
    formatted_name=get_formatted_name('liu','yuchun')
    assert formatted_name=='Liu Yuchun'

def test_first_last_middle_name():
    """能够正确处理像A B C这样的姓名吗?"""
    formatted_name=get_formatted_name('A','C',"b")
    assert formatted_name