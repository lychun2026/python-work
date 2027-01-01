"""国家信息整合的小工具。

修正点（相对原版）：
1. population 的默认值由 '' 改为 None，便于区分"没传"与"传了空值"；
2. 拼接前把各字段 strip 后放入列表，最后用单个空格 join，
   因此省略人口时不会再产生 "China Beijing " 这种尾部空格；
3. population 传入 None / 空串 / 纯空格时直接忽略，而不会拼出 "None"；
4. 增加类型校验与非空校验，参数写错时立刻抛出清晰异常；
5. 补齐类型标注、docstring 与文件末尾换行。
"""

from __future__ import annotations

from typing import Optional, Union

__all__ = ["country_info"]

PopulationT = Union[str, int, float]


def country_info(
    country: str,
    capital: str,
    population: Optional[PopulationT] = None,
) -> str:
    """把某个国家的名称、首都与人口整合为一行文本。

    Args:
        country: 国家名称，例如 "China"，不能为空。
        capital: 首都名称，例如 "Beijing"，不能为空。
        population: 人口数量，可省略；为 None、空串或纯空格时不参与拼接。

    Returns:
        以单个空格分隔的信息串，例如 "China Beijing 1.4billion"；
        省略人口时结果为 "China Beijing"，末尾不会留下空格。

    Raises:
        TypeError: country 或 capital 不是字符串。
        ValueError: country 或 capital 只包含空白字符。
    """
    _require_text("country", country)
    _require_text("capital", capital)

    parts = [country.strip(), capital.strip()]

    if population is not None:
        text = str(population).strip()
        if text:
            parts.append(text)

    return " ".join(parts)


def _require_text(name: str, value: object) -> None:
    """校验必填文本参数，避免 None、数字或空串悄悄拼进结果。"""
    if not isinstance(value, str):
        raise TypeError(f"{name} 必须是字符串，收到 {type(value).__name__}: {value!r}")
    if not value.strip():
        raise ValueError(f"{name} 不能是空字符串")
