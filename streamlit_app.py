# streamlit_app.py
import streamlit as st

from config import DISCOUNT_RATE, EXIT_PROBABILITY, MIN_IRR
from data_generator import generate_raw_projects
from screening import screen_projects
from lookthrough import calculate_lookthrough
from valuation import apply_discount_valuation
from exit_simulation import simulate_exit
from portfolio import simulate_portfolio_monitoring, aggregate_portfolio_metrics
from charts_page import render_charts_page  # 新增分页可视化模块

# -----------------------------
# 页面配置
# -----------------------------
st.set_page_config(
    page_title="S基金投资流程模拟",
    layout="wide"
)

st.title("S基金投资全流程模拟 Dashboard")

# -----------------------------
# 左侧参数控件
# -----------------------------
st.sidebar.header("参数设置")
discount_rate = st.sidebar.slider("折价比例", 0.0, 0.5, DISCOUNT_RATE, 0.01)
exit_prob = st.sidebar.slider("Exit 成功概率", 0.0, 1.0, EXIT_PROBABILITY, 0.01)
min_irr = st.sidebar.slider("最低筛选 IRR", 0.0, 0.3, MIN_IRR, 0.01)
num_projects = st.sidebar.number_input("模拟项目数量", 5, 50, 12)

# -----------------------------
# 1. 生成模拟数据
# -----------------------------
st.subheader("Step 1: 项目生成")
df_raw = generate_raw_projects(num_projects=num_projects)
st.dataframe(df_raw.head(), use_container_width=True)

# -----------------------------
# 2. Screening
# -----------------------------
st.subheader("Step 2: 项目筛选")
df_screened = screen_projects(df_raw, min_irr=min_irr)
st.dataframe(df_screened, use_container_width=True)

# -----------------------------
# 3. Look-through 分析
# -----------------------------
st.subheader("Step 3: Look-through 分析")
df_lookthrough = calculate_lookthrough(df_screened)
st.dataframe(df_lookthrough, use_container_width=True)

# -----------------------------
# 4. 折价估值
# -----------------------------
st.subheader("Step 4: 折价估值")
df_valuation = apply_discount_valuation(df_lookthrough, discount_rate)
st.dataframe(df_valuation, use_container_width=True)

# -----------------------------
# 5. Exit 情景模拟
# -----------------------------
st.subheader("Step 5: Exit 模拟")
df_exit = simulate_exit(df_valuation, exit_prob)
st.dataframe(df_exit, use_container_width=True)

# -----------------------------
# 6. 投后监控
# -----------------------------
st.subheader("Step 6: 投后监控")
df_portfolio = simulate_portfolio_monitoring(df_exit)
st.dataframe(df_portfolio, use_container_width=True)

# -----------------------------
# 7. 汇总组合指标
# -----------------------------
st.subheader("Step 7: 组合指标")
metrics = aggregate_portfolio_metrics(df_portfolio)
st.dataframe(metrics, use_container_width=True)

# -----------------------------
# 8. 分页图表可视化
# -----------------------------
st.divider()
render_charts_page(df_portfolio, metrics)

# -----------------------------
# 9. 可下载 CSV
# -----------------------------
st.subheader("下载数据")
csv = df_portfolio.to_csv(index=False).encode('utf-8')
st.download_button(
    label="下载项目数据 CSV",
    data=csv,
    file_name='portfolio_data.csv',
    mime='text/csv'
)