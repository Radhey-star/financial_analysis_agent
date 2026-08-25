from financial_data import FinancialData
from ratios import RatioEngine


def main():

    financials = FinancialData(
        revenue=100000,
        gross_profit=40000,
        operating_income=15000,
        net_income=10000,
        total_assets=200000,
        total_liabilities=120000,
        shareholders_equity=80000,
        current_assets=50000,
        current_liabilities=30000,
    )

    engine = RatioEngine()

    ratios = engine.calculate(financials)

    print("\nFinancial Analysis")
    print("==================")

    print(f"Revenue: ${financials.revenue:,.2f}")
    print(f"Net Income: ${financials.net_income:,.2f}")

    print("\nFinancial Ratios")
    print("================")

    print(f"Gross Margin: {ratios.gross_margin * 100:.2f}%")
    print(f"Operating Margin: {ratios.operating_margin * 100:.2f}%")
    print(f"Net Profit Margin: {ratios.net_profit_margin * 100:.2f}%")
    print(f"Current Ratio: {ratios.current_ratio:.2f}")
    print(f"Debt-to-Assets: {ratios.debt_to_assets * 100:.2f}%")
    print(f"ROA: {ratios.roa * 100:.2f}%")
    print(f"ROE: {ratios.roe * 100:.2f}%")


if __name__ == "__main__":
    main()