import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Insurance Claims Analysis",
    page_icon="📊",
    layout="wide"
)


st.title("📊 Insurance Claims Analysis")
st.write("Analyze insurance claims, customers, policies and financial information.")


insurance = pd.read_csv("insurance_claims_analysis_1500_25_columns.csv")

insurance["Claim_Date"] = pd.to_datetime(insurance["Claim_Date"])
insurance["Policy_Start_Date"] = pd.to_datetime(
    insurance["Policy_Start_Date"]
)


st.sidebar.title("🔍 Filters")

policy_filter = st.sidebar.multiselect(
    "Policy Type",
    insurance["Policy_Type"].unique(),
    default=insurance["Policy_Type"].unique()
)

status_filter = st.sidebar.multiselect(
    "Claim Status",
    insurance["Claim_Status"].unique(),
    default=insurance["Claim_Status"].unique()
)

gender_filter = st.sidebar.multiselect(
    "Gender",
    insurance["Gender"].unique(),
    default=insurance["Gender"].unique()
)


data = insurance[
    (insurance["Policy_Type"].isin(policy_filter)) &
    (insurance["Claim_Status"].isin(status_filter)) &
    (insurance["Gender"].isin(gender_filter))
].copy()

st.subheader("📌 Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Claims",
    len(data)
)

col2.metric(
    "Total Claim Amount",
    f"₹{data['Claim_Amount'].sum():,.0f}"
)

col3.metric(
    "Average Claim Amount",
    f"₹{data['Claim_Amount'].mean():,.0f}"
)

col4.metric(
    "Average Premium",
    f"₹{data['Premium_Amount'].mean():,.0f}"
)


with st.expander("📋 View Dataset"):
    st.dataframe(
        data,
        use_container_width=True
    )


tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📊 Claim Analysis",
        "👥 Customer Analysis",
        "💰 Financial Analysis",
        "📈 Advanced Analysis"
    ]
)

with tab1:

    st.header("📊 Claim Analysis")

    st.subheader("1. Number of Claims by Policy Type")

    graph1 = data["Policy_Type"].value_counts()

    Policy = graph1.index
    Claims = graph1.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Policy,
        Claims,
        width=0.55,
        color="#6C5CE7"
    )

    ax.set_title(
        "Number of Claims by Policy Type",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Policy Type")
    ax.set_ylabel("Number of Claims")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    plt.xticks(rotation=0)

    st.pyplot(fig, use_container_width=False)

    st.subheader("2. Top 10 States by Total Claim Amount")

    graph2 = (
        data.groupby("State")["Claim_Amount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    State = graph2.index
    Claim = graph2.values

    fig, ax = plt.subplots(figsize=(7, 4.5))

    ax.barh(
        State,
        Claim,
        color="#00B894"
    )

    ax.set_title(
        "Top 10 States by Total Claim Amount",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Total Claim Amount")
    ax.set_ylabel("State")

    ax.invert_yaxis()

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)

    st.subheader("3. Percentage of Claims by Claim Status")

    graph3 = data["Claim_Status"].value_counts()

    Status = graph3.index
    Claims = graph3.values

    fig, ax = plt.subplots(figsize=(6, 5))

    ax.pie(
        Claims,
        labels=Status,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.40},
        colors=[
            "#6C5CE7",
            "#00B894",
            "#FDCB6E",
            "#E17055"
        ]
    )

    ax.set_title(
        "Percentage of Claims by Claim Status",
        fontsize=15,
        fontweight="bold"
    )

    st.pyplot(fig, use_container_width=False)

    st.subheader("4. Top Claim Reasons")

    graph4 = data["Claim_Reason"].value_counts().head(10)

    Reason = graph4.index
    Claims = graph4.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Reason,
        Claims,
        color="#E84393"
    )

    ax.set_title(
        "Top Claim Reasons",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Claim Reason")
    ax.set_ylabel("Number of Claims")

    plt.xticks(
        rotation=45,
        ha="right"
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)

with tab2:

    st.header("👥 Customer Analysis")

    st.subheader("5. Percentage of Customers by Gender")

    graph5 = data["Gender"].value_counts()

    Gender = graph5.index
    Count = graph5.values

    fig, ax = plt.subplots(figsize=(6, 5))

    ax.pie(
        Count,
        labels=Gender,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.40},
        colors=[
            "#0984E3",
            "#FD79A8"
        ]
    )

    ax.set_title(
        "Percentage of Customers by Gender",
        fontsize=15,
        fontweight="bold"
    )

    st.pyplot(fig, use_container_width=False)

    st.subheader("6. Distribution of Customer Ages")

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.hist(
        data["Customer_Age"],
        bins=10,
        color="#FDCB6E",
        edgecolor="black"
    )

    ax.set_title(
        "Distribution of Customer Ages",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Customer Age")
    ax.set_ylabel("Number of Customers")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)

    st.subheader("7. Number of Customers by Age Group")

    data["Age_Group"] = pd.cut(
        data["Customer_Age"],
        bins=[17, 25, 35, 45, 55, 65, 100],
        labels=[
            "18-25",
            "26-35",
            "36-45",
            "46-55",
            "56-65",
            "66+"
        ]
    )

    graph7 = (
        data["Age_Group"]
        .value_counts()
        .sort_index()
    )

    Age = graph7.index
    Count = graph7.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Age,
        Count,
        color="#A29BFE"
    )

    ax.set_title(
        "Number of Customers by Age Group",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Age Group")
    ax.set_ylabel("Number of Customers")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)



    st.subheader("8. Average Claim Amount by Gender")

    graph8 = (
        data.groupby("Gender")["Claim_Amount"]
        .mean()
        .sort_values(ascending=False)
    )

    Gender = graph8.index
    Claim = graph8.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Gender,
        Claim,
        color="#00CEC9",
        width=0.5
    )

    ax.set_title(
        "Average Claim Amount by Gender",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Gender")
    ax.set_ylabel("Average Claim Amount")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)


with tab3:

    st.header("💰 Financial Analysis")

    st.subheader("9. Distribution of Claim Amount")

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.hist(
        data["Claim_Amount"],
        bins=20,
        color="#74B9FF",
        edgecolor="black"
    )

    ax.set_title(
        "Distribution of Claim Amount",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Claim Amount")
    ax.set_ylabel("Number of Claims")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)


    st.subheader("10. Average Claim Amount by Policy Type")

    graph10 = (
        data.groupby("Policy_Type")["Claim_Amount"]
        .mean()
        .sort_values(ascending=False)
    )

    Policy = graph10.index
    Claim = graph10.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Policy,
        Claim,
        color="#FF7675",
        width=0.55
    )

    ax.set_title(
        "Average Claim Amount by Policy Type",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Policy Type")
    ax.set_ylabel("Average Claim Amount")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)


    st.subheader("11. Total Premium Amount vs Total Claim Amount")

    graph11 = (
        data.groupby("Policy_Type")[
            ["Premium_Amount", "Claim_Amount"]
        ].sum()
    )

    Policy = graph11.index
    Premium = graph11["Premium_Amount"]
    Claim = graph11["Claim_Amount"]

    x = np.arange(len(Policy))
    width = 0.35

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        x - width/2,
        Premium,
        width,
        label="Premium Amount",
        color="#00B894"
    )

    ax.bar(
        x + width/2,
        Claim,
        width,
        label="Claim Amount",
        color="#E17055"
    )

    ax.set_title(
        "Total Premium vs Total Claim Amount",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Policy Type")
    ax.set_ylabel("Total Amount")

    ax.set_xticks(x)
    ax.set_xticklabels(Policy)

    ax.legend()

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)


    st.subheader("12. Average Claim-to-Premium Ratio")

    graph12 = (
        data.groupby("Policy_Type")["Claim_to_Premium_Ratio"]
        .mean()
        .sort_values(ascending=False)
    )

    Policy = graph12.index
    Ratio = graph12.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Policy,
        Ratio,
        color="#FDCB6E",
        width=0.55
    )

    ax.set_title(
        "Average Claim-to-Premium Ratio",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Policy Type")
    ax.set_ylabel("Claim-to-Premium Ratio")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)

with tab4:

    st.header("📈 Advanced Analysis")

    st.subheader("13. Premium Amount vs Claim Amount")

    fig, ax = plt.subplots(figsize=(7, 4.5))

    ax.scatter(
        data["Premium_Amount"],
        data["Claim_Amount"],
        alpha=0.5,
        color="#6C5CE7"
    )

    ax.set_title(
        "Premium Amount vs Claim Amount",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Premium Amount")
    ax.set_ylabel("Claim Amount")

    ax.grid(
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)

    st.subheader("14. Monthly Total Claim Amount")

    monthly_claims = (
        data.set_index("Claim_Date")
        .resample("ME")["Claim_Amount"]
        .sum()
    )

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        monthly_claims.index,
        monthly_claims.values,
        marker="o",
        color="#E84393"
    )

    ax.set_title(
        "Monthly Total Claim Amount",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Month")
    ax.set_ylabel("Total Claim Amount")

    plt.xticks(rotation=45)

    ax.grid(
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)


    st.subheader("15. Fraudulent vs Non-Fraudulent Claims")

    graph15 = data["Fraud_Flag"].value_counts()

    Fraud = graph15.index
    Claims = graph15.values

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        Fraud,
        Claims,
        color=["#D63031", "#00B894"],
        width=0.5
    )

    ax.set_title(
        "Fraudulent vs Non-Fraudulent Claims",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Fraud Flag")
    ax.set_ylabel("Number of Claims")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    st.pyplot(fig, use_container_width=False)

    st.subheader("16. Claims by Payment Method")

    graph16 = data["Payment_Method"].value_counts()

    Payment = graph16.index
    Claims = graph16.values

    fig, ax = plt.subplots(figsize=(6, 5))

    ax.pie(
        Claims,
        labels=Payment,
        autopct="%1.1f%%",
        startangle=90,
        colors=[
            "#6C5CE7",
            "#00B894",
            "#FDCB6E",
            "#E84393"
        ]
    )

    ax.set_title(
        "Claims by Payment Method",
        fontsize=15,
        fontweight="bold"
    )

    st.pyplot(fig, use_container_width=False)

st.sidebar.markdown("---")

st.sidebar.info(
    "📊 Insurance Claims Analysis"
)