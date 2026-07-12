import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

st.set_page_config(page_title="Weather Analysis", page_icon="🌦️", layout="wide")

st.markdown(
    "<h1 style='text-align: center; color: #4A90D9;'>🌦️ Weather Analysis</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align: center; color: grey;'>Explore India's climate data across states</p>",
    unsafe_allow_html=True
)
st.divider()

climate_data = pd.read_csv("Indian_Climate_Dataset_2024_2025.csv", index_col="State")
climate_data.drop(columns=["Date", "City"], inplace=True)

# ---------- State Summary Section ----------
st.subheader("📍 State Summary")

state = st.selectbox("Choose a state", sorted(climate_data.index.unique()))
state_summary = climate_data.loc[state].mean(numeric_only=True)

# Show key metrics as cards instead of a plain table
cols = st.columns(4)
metric_keys = list(state_summary.index)[:4]   # first 4 params as highlighted cards
for col, key in zip(cols, metric_keys):
    col.metric(key, f"{state_summary[key]:.1f}")

with st.expander("View full summary table"):
    st.dataframe(
        state_summary.to_frame(name=state).style.background_gradient(cmap="Blues"),
        use_container_width=True
    )

st.divider()

# ---------- Comparison Chart Section ----------
st.subheader("📈 Compare States")

col1, col2 = st.columns(2)
with col1:
    param = st.selectbox("Parameter", climate_data.columns)
with col2:
    states = st.multiselect("Select states to compare", sorted(climate_data.index.unique()))

if states:
    values = [climate_data.loc[s, param].mean(numeric_only=True) for s in states]
    result_df = pd.DataFrame({"State": states, param: values})

    chart = (
        alt.Chart(result_df)
        .mark_line(point=alt.OverlayMarkDef(size=80, filled=True, color="#4A90D9"), color="#4A90D9", strokeWidth=3)
        .encode(
            x=alt.X("State", sort=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y(param, scale=alt.Scale(zero=False), title=param),
            tooltip=["State", param]
        )
        .properties(height=400)
        .interactive()
    )

    st.altair_chart(chart, use_container_width=True)
else:
    st.info("Select at least one state above to see the comparison chart.")

st.divider()