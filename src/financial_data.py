from dataclasses import dataclass


@dataclass
class FinancialData:
    revenue: float
    gross_profit: float
    operating_income: float
    net_income: float

    total_assets: float
    total_liabilities: float
    shareholders_equity: float

    current_assets: float
    current_liabilities: float