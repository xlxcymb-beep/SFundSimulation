# charts_page.py

import streamlit as st
import plotly.express as px


def render_charts_page(df_portfolio, metrics=None):
    st.header("📊 S基金投资组合可视化分析")

    if df_portfolio is None or df_portfolio.empty:
        st.warning("暂无可视化数据，请先完成底层数据模拟。")
        return

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "NAV贡献",
        "行业分布",
        "IRR分布",
        "MOIC分析",
        "投后监控"
    ])

    # -----------------------------
    # Tab 1: NAV贡献
    # -----------------------------
    with tab1:
        st.subheader("项目 NAV 贡献分析")

        fig_nav = px.bar(
            df_portfolio.sort_values("Current_NAV", ascending=False),
            x="Project_ID",
            y="Current_NAV",
            color="Industry",
            text="Current_NAV",
            hover_data=[
                "Company_Name",
                "Industry",
                "Expected_IRR",
                "Expected_Multiple",
                "Status"
            ],
            title="各项目 Current NAV 贡献"
        )

        fig_nav.update_layout(
            xaxis_title="Project ID",
            yaxis_title="Current NAV",
            xaxis_tickangle=-45
        )

        st.plotly_chart(fig_nav, use_container_width=True)

        st.dataframe(
            df_portfolio[
                [
                    "Project_ID",
                    "Company_Name",
                    "Industry",
                    "Current_NAV",
                    "NAV_Weight",
                    "NAV_Contribution_Rank"
                ]
            ].sort_values("Current_NAV", ascending=False),
            use_container_width=True
        )

    # -----------------------------
    # Tab 2: 行业分布
    # -----------------------------
    with tab2:
        st.subheader("行业分布分析")

        industry_nav = (
            df_portfolio
            .groupby("Industry", as_index=False)["Current_NAV"]
            .sum()
            .sort_values("Current_NAV", ascending=False)
        )

        fig_industry = px.pie(
            industry_nav,
            names="Industry",
            values="Current_NAV",
            hole=0.35,
            title="按 NAV 统计的行业分布"
        )

        st.plotly_chart(fig_industry, use_container_width=True)

        st.dataframe(industry_nav, use_container_width=True)

    # -----------------------------
    # Tab 3: IRR分布
    # -----------------------------
    with tab3:
        st.subheader("Expected IRR 分布")

        fig_irr = px.histogram(
            df_portfolio,
            x="Expected_IRR",
            nbins=10,
            color="Industry",
            title="项目 Expected IRR 分布"
        )

        fig_irr.update_layout(
            xaxis_title="Expected IRR",
            yaxis_title="项目数量"
        )

        st.plotly_chart(fig_irr, use_container_width=True)

        fig_irr_bar = px.bar(
            df_portfolio.sort_values("Expected_IRR", ascending=False),
            x="Project_ID",
            y="Expected_IRR",
            color="Industry",
            hover_data=["Company_Name", "Expected_Multiple", "Exit_Probability"],
            title="各项目 Expected IRR 排序"
        )

        st.plotly_chart(fig_irr_bar, use_container_width=True)

    # -----------------------------
    # Tab 4: MOIC分析
    # -----------------------------
    with tab4:
        st.subheader("MOIC 与 IRR 关系分析")

        fig_scatter = px.scatter(
            df_portfolio,
            x="Expected_IRR",
            y="Realized_MOIC",
            size="Current_NAV",
            color="Industry",
            hover_data=[
                "Project_ID",
                "Company_Name",
                "Purchase_Price",
                "Realized_Exit_Value",
                "Exit_Success"
            ],
            title="Expected IRR vs Realized MOIC"
        )

        fig_scatter.update_layout(
            xaxis_title="Expected IRR",
            yaxis_title="Realized MOIC"
        )

        st.plotly_chart(fig_scatter, use_container_width=True)

        fig_moic = px.bar(
            df_portfolio.sort_values("Realized_MOIC", ascending=False),
            x="Project_ID",
            y="Realized_MOIC",
            color="Exit_Success",
            hover_data=["Company_Name", "Industry", "Realized_Profit"],
            title="各项目 Realized MOIC 排序"
        )

        st.plotly_chart(fig_moic, use_container_width=True)

    # -----------------------------
    # Tab 5: 投后监控
    # -----------------------------
    with tab5:
        st.subheader("投后监控与现金流分析")

        cashflow_df = df_portfolio[
            [
                "Project_ID",
                "Year_1_Cash_Distribution",
                "Year_2_Cash_Distribution",
                "Remaining_NAV"
            ]
        ]

        cashflow_long = cashflow_df.melt(
            id_vars="Project_ID",
            value_vars=[
                "Year_1_Cash_Distribution",
                "Year_2_Cash_Distribution",
                "Remaining_NAV"
            ],
            var_name="Cashflow_Type",
            value_name="Amount"
        )

        fig_cashflow = px.bar(
            cashflow_long,
            x="Project_ID",
            y="Amount",
            color="Cashflow_Type",
            title="项目层面现金流与剩余 NAV"
        )

        st.plotly_chart(fig_cashflow, use_container_width=True)

        flag_summary = (
            df_portfolio
            .groupby("Monitoring_Flag", as_index=False)["Project_ID"]
            .count()
            .rename(columns={"Project_ID": "Project_Count"})
        )

        fig_flag = px.pie(
            flag_summary,
            names="Monitoring_Flag",
            values="Project_Count",
            title="投后监控风险状态分布"
        )

        st.plotly_chart(fig_flag, use_container_width=True)

        st.dataframe(
            df_portfolio[
                [
                    "Project_ID",
                    "Company_Name",
                    "Status",
                    "Exit_Success",
                    "Monitoring_Flag",
                    "Year_1_Cash_Distribution",
                    "Year_2_Cash_Distribution",
                    "Remaining_NAV"
                ]
            ],
            use_container_width=True
        )