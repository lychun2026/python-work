"""country_function.country_info 的单元测试。

修正点（相对原版）：
1. 测试函数命名为 test_*，含义清楚，pytest / unittest 都能识别；
2. 补上"省略人口"的用例——原实现的尾部空格 bug 正是因为没有这个用例才漏掉；
3. 用 parametrize 覆盖空串、纯空格、数字、0、多余空格等边界；
4. 增加非法入参的异常用例，并给断言加上可读的失败信息。
"""

import pytest

from country_function import country_info


def test_with_population():
    """完整输入：China / Beijing / 1.4billion。"""
    assert country_info("China", "Beijing", "1.4billion") == "China Beijing 1.4billion"


def test_population_omitted_has_no_trailing_space():
    """省略人口时结果不能带尾部空格（原实现的 bug）。"""
    result = country_info("China", "Beijing")
    assert result == "China Beijing", f"期望 'China Beijing'，实际 {result!r}"


@pytest.mark.parametrize(
    "population",
    [None, "", "   "],
    ids=["none", "empty", "blank"],
)
def test_blank_population_is_ignored(population):
    """None / 空串 / 纯空格都应等价于"没有人口信息"。"""
    assert country_info("China", "Beijing", population) == "China Beijing"


def test_numeric_population_is_accepted():
    """人口可以是数字，拼接时转成字符串。"""
    assert country_info("China", "Beijing", 1_400_000_000) == "China Beijing 1400000000"


def test_zero_population_is_not_dropped():
    """0 是有效值，不能被当成空值丢掉。"""
    assert country_info("Antarctica", "—", 0) == "Antarctica — 0"


def test_extra_whitespace_is_stripped():
    """各字段首尾空白应被清理，结果中不会出现连续空格。"""
    assert country_info("  China ", " Beijing  ", " 1.4billion ") == "China Beijing 1.4billion"


@pytest.mark.parametrize(
    "country, capital",
    [("", "Beijing"), ("   ", "Beijing"), ("China", "")],
    ids=["empty-country", "blank-country", "empty-capital"],
)
def test_missing_required_text_raises_value_error(country, capital):
    """必填字段为空时应当明确报错，而不是返回残缺字符串。"""
    with pytest.raises(ValueError):
        country_info(country, capital)


@pytest.mark.parametrize("bad_country", [None, 123], ids=["none", "int"])
def test_non_string_country_raises_type_error(bad_country):
    """类型写错时应当立刻抛出 TypeError。"""
    with pytest.raises(TypeError):
        country_info(bad_country, "Beijing")
