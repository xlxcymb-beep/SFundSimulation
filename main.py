# main.py

from data_generator import run_data_generation
from screening import run_screening
from lookthrough import run_lookthrough
from valuation import run_valuation
from exit_simulation import run_exit_simulation
from portfolio import run_portfolio


def main():
    print("\nSTART S FUND SIMULATION PIPELINE\n")

    # Step 1: 生成原始项目数据
    raw_projects = run_data_generation()

    # Step 2: 项目筛选
    screened_projects = run_screening()

    # Step 3: Look-through 分析
    lookthrough_projects = run_lookthrough()

    # Step 4: 折价估值
    discounted_projects = run_valuation()

    # Step 5: Exit 情景模拟
    exit_projects = run_exit_simulation()

    # Step 6: 投后监控 + 组合指标
    portfolio_projects, portfolio_metrics = run_portfolio()

    print("\nPIPELINE FINISHED SUCCESSFULLY\n")
    print("Final Portfolio Metrics:")
    print(portfolio_metrics)


if __name__ == "__main__":
    main()