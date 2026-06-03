# visualization.py
import matplotlib.pyplot as plt

def generate_project_plots(df_projects):
    plt.figure(figsize=(8,5))
    plt.bar(df_projects["ProjectID"], df_projects["Discounted_NAV"])
    plt.title("项目折价后 NAV")
    plt.xlabel("Project")
    plt.ylabel("NAV ($)")
    plt.show()

def generate_portfolio_charts(metrics_dict):
    print("基金总 NAV:", metrics_dict["NAV"])
    print("TVPI:", metrics_dict["TVPI"])
    print("平均 IRR:", metrics_dict["IRR"])