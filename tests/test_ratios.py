import pytest

from src.ratios import (
    gross_margin,
    operating_margin,
    net_profit_margin,
    current_ratio,
    debt_to_assets,
    return_on_assets,
    return_on_equity,
)


def test_gross_margin():
    result = gross_margin(40000, 100000)

    assert result == 0.40


def test_operating_margin():
    result = operating_margin(15000, 100000)

    assert result == 0.15


def test_net_profit_margin():
    result = net_profit_margin(10000, 100000)

    assert result == 0.10


def test_current_ratio():
    result = current_ratio(50000, 30000)

    assert result == pytest.approx(1.6666667)


def test_debt_to_assets():
    result = debt_to_assets(120000, 200000)

    assert result == 0.60


def test_return_on_assets():
    result = return_on_assets(10000, 200000)

    assert result == 0.05


def test_return_on_equity():
    result = return_on_equity(10000, 80000)

    assert result == 0.125


def test_division_by_zero():
    with pytest.raises(ValueError):
        net_profit_margin(10000, 0)