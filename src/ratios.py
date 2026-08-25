from dataclasses import dataclass

from financial_data import FinancialData


def safe_divide(numerator, denominator):
    """
    Safely divide two numbers.
    """

    if denominator == 0:
        raise ValueError("Denominator cannot be zero.")

    return numerator / denominator


def gross_margin(gross_profit, revenue):
    return safe_divide(gross_profit, revenue)


def operating_margin(operating_income, revenue):
    return safe_divide(operating_income, revenue)


def net_profit_margin(net_income, revenue):
    return safe_divide(net_income, revenue)


def current_ratio(current_assets, current_liabilities):
    return safe_divide(current_assets, current_liabilities)


def debt_to_assets(total_liabilities, total_assets):
    return safe_divide(total_liabilities, total_assets)


def return_on_assets(net_income, total_assets):
    return safe_divide(net_income, total_assets)


def return_on_equity(net_income, shareholders_equity):
    return safe_divide(net_income, shareholders_equity)


@dataclass
class RatioResults:
    gross_margin: float
    operating_margin: float
    net_profit_margin: float
    current_ratio: float
    debt_to_assets: float
    roa: float
    roe: float


class RatioEngine:

    def calculate(self, financials: FinancialData) -> RatioResults:

        return RatioResults(
            gross_margin=gross_margin(
                financials.gross_profit,
                financials.revenue,
            ),

            operating_margin=operating_margin(
                financials.operating_income,
                financials.revenue,
            ),

            net_profit_margin=net_profit_margin(
                financials.net_income,
                financials.revenue,
            ),

            current_ratio=current_ratio(
                financials.current_assets,
                financials.current_liabilities,
            ),

            debt_to_assets=debt_to_assets(
                financials.total_liabilities,
                financials.total_assets,
            ),

            roa=return_on_assets(
                financials.net_income,
                financials.total_assets,
            ),

            roe=return_on_equity(
                financials.net_income,
                financials.shareholders_equity,
            ),
        )