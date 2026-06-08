import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Denmark Stress Dashboard",
    layout="wide"
)

st.title("🏠 Denmark Household Stress Dashboard")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

df = pd.read_csv(
    r"D:\sp_python\ReDI_Data_Analytics\Project\Municipality_Stress.csv"
)

# ---------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------

st.sidebar.header("Filters")

# Municipality filter
municipalities = sorted(df["municipality"].dropna().unique())

selected_municipalities = st.sidebar.multiselect(
    "Municipality",
    municipalities,
    default=municipalities
)

# Family type filter
family_types = sorted(df["family_type"].dropna().unique())

selected_family_types = st.sidebar.multiselect(
    "Family Type",
    family_types,
    default=family_types
)

# Year filter
years = sorted(df["year"].unique())

selected_years = st.sidebar.multiselect(
    "Year",
    years,
    default=years
)

# Apply filters
filtered = df[
    (df["municipality"].isin(selected_municipalities))
    &
    (df["family_type"].isin(selected_family_types))
    &
    (df["year"].isin(selected_years))
]

# ---------------------------------------------------
# KPI CARDS
# ---------------------------------------------------

st.subheader("Key Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Stress",
    round(filtered["stress_score"].mean(), 2)
)

col2.metric(
    "Maximum Stress",
    round(filtered["stress_score"].max(), 2)
)

col3.metric(
    "Minimum Stress",
    round(filtered["stress_score"].min(), 2)
)

col4.metric(
    "Records",
    len(filtered)
)

st.divider()

# ---------------------------------------------------
# STRESS OVER TIME
# ---------------------------------------------------

st.header("📈 How Has Stress Evolved Over Time?")

yearly = (
    filtered.groupby("year")["stress_score"]
    .mean()
    .reset_index()
)

fig1 = px.line(
    yearly,
    x="year",
    y="stress_score",
    markers=True,
    title="Average Stress Score by Year"
)

st.plotly_chart(fig1, width="stretch")

# ---------------------------------------------------
# FAMILY TYPE ANALYSIS
# ---------------------------------------------------

st.header("👨‍👩‍👧 Which Household Types Feel Most Stress?")

family_stress = (
    filtered.groupby("family_type")["stress_score"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

fig2 = px.bar(
    family_stress,
    x="family_type",
    y="stress_score",
    color="stress_score",
    title="Average Stress Score by Family Type"
)

st.plotly_chart(fig2, width="stretch")

# ---------------------------------------------------
# MUNICIPALITY ANALYSIS
# ---------------------------------------------------

st.header("🗺 Financial Stress Across Municipalities")

municipality_stress = (
    filtered.groupby("municipality")["stress_score"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

fig3 = px.bar(
    municipality_stress.head(20),
    x="municipality",
    y="stress_score",
    color="stress_score",
    title="Top 20 Municipalities by Stress Score"
)

st.plotly_chart(fig3, width="stretch")

# ---------------------------------------------------
# COPENHAGEN TREND
# ---------------------------------------------------

st.header("🏙 Copenhagen Municipality Trend")

cph = filtered[
    filtered["municipality"] == "Copenhagen"
]

if len(cph) > 0:

    cph_year = (
        cph.groupby("year")["stress_score"]
        .mean()
        .reset_index()
    )

    fig4 = px.line(
        cph_year,
        x="year",
        y="stress_score",
        markers=True,
        title="Copenhagen Stress Score Over Time"
    )

    st.plotly_chart(fig4, width="stretch")

# ---------------------------------------------------
# TOP 10 / BOTTOM 10
# ---------------------------------------------------

st.header("🏆 Highest vs Lowest Stress Municipalities")

left, right = st.columns(2)

with left:

    top10 = (
        filtered.groupby("municipality")["stress_score"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    st.subheader("Top 10 Highest Stress")
    st.dataframe(top10)

with right:

    bottom10 = (
        filtered.groupby("municipality")["stress_score"]
        .mean()
        .sort_values()
        .head(10)
    )

    st.subheader("Top 10 Lowest Stress")
    st.dataframe(bottom10)

# ---------------------------------------------------
# DATA TABLE
# ---------------------------------------------------

with st.expander("View Data"):

    st.dataframe(filtered)

   