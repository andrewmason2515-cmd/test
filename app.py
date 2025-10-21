import pandas as pd
import streamlit as st
import altair as alt
import plotly.express as px

st.badge("🚧 WIP 🚧", color="orange")

st.set_page_config(
    page_title="BASE DigiBattPass",
    page_icon="🔋",
    # layout="wide",
)
df = pd.read_csv("data/data.csv")

st.write("""
# 🔋 BASE DigiBattPass
""")


df["color"] = df["SoH"].apply(
    lambda x: "#008000" if x > 0.8 else ("#f7e73d" if x > 0.5 else "#e25151")
)
df["size"] = 5000 * df["RUL"]

st.map(df, color="color", size="size")
# create three columns
kpi1, kpi2, kpi3 = st.columns(3)

total_mean_rul = df["RUL"].mean().round(3)
total_mean_soh = df["SoH"].mean().round(3)
total_mean_soc = df["SoC"].mean().round(3)

# fill in those three columns with respective metrics or KPIs
kpi1.metric(
    label="Mean Remaining Useful Lifetime (RUL)",
    value=total_mean_rul,
    border=True,
)

kpi2.metric(
    label="Mean State of Health (SOH)",
    value=total_mean_soh,
    border=True,
)

kpi3.metric(
    label="Mean State of Charge (SoC)",
    value=total_mean_soc,
    border=True,
)

sunburst = px.sunburst(
    df,
    path=["location", "compliant"],
    # values="name",
    color="compliant",
    title="LCA Overview",
)

vendor_selector = st.selectbox("Select the Battery Vendor", pd.unique(df["location"]))
df = df[df["location"] == vendor_selector]

gdf = df.groupby(["location", "compliant"]).agg({"name": "count"})
gdf = gdf.reset_index()

histogram = (
    alt.Chart(df)
    .mark_bar()
    .encode(alt.X("RUL:Q", bin=True), alt.Y("count():Q"))
    .properties(title="Histogramm von Werten")
)
st.altair_chart(histogram)

# create three columns
kpi1, kpi2, kpi3 = st.columns(3)

mean_rul = df["RUL"].mean().round(3)
mean_soh = df["SoH"].mean().round(3)
mean_soc = df["SoC"].mean().round(3)

# fill in those three columns with respective metrics or KPIs
kpi1.metric(
    label="Mean Remaining Useful Lifetime (RUL)",
    value=mean_rul,
    delta=(mean_rul - total_mean_rul).round(3),
    border=True,
)

kpi2.metric(
    label="Mean State of Health (SOH)",
    value=mean_soh,
    delta=(mean_soh - total_mean_soh).round(3),
    border=True,
)

kpi3.metric(
    label="Mean State of Charge (SoC)",
    value=mean_soc,
    delta=(mean_soc - total_mean_soc).round(3),
    border=True,
)

mean_rul = df["RUL"].mean().round(3)
mean_soh = df["SoH"].mean().round(3)
mean_soc = df["SoC"].mean().round(3)

battery_selector = st.selectbox("Select the Battery", pd.unique(df["name"]))

df = df[df["name"] == battery_selector]

# create three columns
kpi1, kpi2, kpi3 = st.columns(3)

# fill in those three columns with respective metrics or KPIs
kpi1.metric(
    label="Useful Lifetime (RUL)",
    value=df["RUL"].mean().round(3),
    delta=(df["RUL"].mean().round(3) - mean_rul).round(3),
    border=True,
)

kpi2.metric(
    label="State of Health (SOH)",
    value=df["SoH"].mean().round(3),
    delta=(df["SoH"].mean().round(3) - mean_soh).round(3),
    border=True,
)

kpi3.metric(
    label="State of Charge (SoC)",
    value=df["SoC"].mean().round(3),
    delta=(df["SoC"].mean() - mean_soc).round(3),
    border=True,
)

with st.sidebar:
    st.write("Hello 👋 How can I help you?")
    prompt = st.chat_input("Say something")
    if prompt:
        with st.chat_message("user"):
            st.write(
                "Sorry, I can not help you with that. Do you want to call our support team?"
            )
            st.button("No")


# create three columns
esg_e, esg_s, esg_g = st.columns(3)

# fill in those three columns with respective metrics or KPIs
kpi1.metric(
    label="ESG: Environment",
    value=100,
    border=True,
)

kpi2.metric(
    label="ESG: Social",
    value=100,
    border=True,
)

kpi3.metric(
    label="ESG: Governance",
    value=100,
    border=True,
)

st.divider()

div = int(int(df.iloc[0]["name"][-3:]) // 2 == 0)
data = pd.read_csv(f"data/massbalance{div}.csv")
esg_score = (data["esg"] * data["content"]).sum().round(3)

# data = px.data.gapminder().query("year == 2007")
st.plotly_chart(
    px.sunburst(
        data,
        path=["resource", "continent", "country"],
        values="content",
        color="esg",
        title=f"ESG Overview (Total Score: {esg_score})",
        color_continuous_scale="rdylgn",
    )
)

st.divider()

st.write("""
## Recommendations

According to the above data, we recommend the following actions:
- Use battery as intended.
- Change supplier of Nickel to be more ESG-friendly.
""")