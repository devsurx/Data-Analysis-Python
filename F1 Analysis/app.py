import fastf1 as f1
import pandas as pd
import numpy as np
import streamlit as st
import altair as alt

# Response"

# RoundNumber                                                   16
# Country                                                    Italy
# Location                                                   Monza
# OfficialEventName    FORMULA 1 PIRELLI GRAN PREMIO D’ITALIA 2024
# EventDate                                    2024-09-01 00:00:00
# EventName                                     Italian Grand Prix
# EventFormat                                         conventional
# Session1                                              Practice 1
# Session1Date                           2024-08-30 13:30:00+02:00
# Session1DateUtc                              2024-08-30 11:30:00
# Session2                                              Practice 2
# Session2Date                           2024-08-30 17:00:00+02:00
# Session2DateUtc                              2024-08-30 15:00:00
# Session3                                              Practice 3
# Session3Date                           2024-08-31 12:30:00+02:00
# Session3DateUtc                              2024-08-31 10:30:00
# Session4                                              Qualifying
# Session4Date                           2024-08-31 16:00:00+02:00
# Session4DateUtc                              2024-08-31 14:00:00
# Session5                                                    Race
# Session5Date                           2024-09-01 15:00:00+02:00
# Session5DateUtc                              2024-09-01 13:00:00
# F1ApiSupport                                                True
# Name: 16, dtype: object

st.markdown("<h2 style='text-align:center'>🔴 --- F1 Stat Analyzer --- 🔴</h4>", unsafe_allow_html=True)
st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    season_selection = st.selectbox("Season", range(2018, 2026))
    
schedule = f1.get_event_schedule(season_selection)
races = schedule["Country"].tolist()

with col2:
    race_selection = st.selectbox("Race", races)

event = f1.get_event(season_selection, race_selection)

with col3:
    SESSION_CODE_MAP = {
        "Practice 1": "FP1", "Practice 2": "FP2", "Practice 3": "FP3",
        "Qualifying": "Q", "Race": "R"
    }
    
    session_selection = st.selectbox("Session", list(SESSION_CODE_MAP.keys()))
    session_identifier = SESSION_CODE_MAP[session_selection]

    session = f1.get_session(season_selection, race_selection, session_identifier)
    session.load()

drivers_df = session.results["Abbreviation"]

with col1:
    st.markdown(f"<div style='width: 200px;height: 150px;background-color: black;border-radius: 20px;boxisizing: border-box;padding: 15px'><h5 style='color: gray'>Winner</h5><h3>{session.results.iloc[0]["FullName"]}</h3></div>", unsafe_allow_html=True)

with col2:
    fastest_lap = session.laps.pick_fastest()
    total_seconds = fastest_lap["LapTime"].total_seconds()
    minutes = int(total_seconds // 60)
    seconds = total_seconds % 60
    formatted_time = f"{minutes}:{seconds:06.3f}"

    st.markdown(f"<div style='width: 200px;height: 150px;background-color: black;border-radius: 20px;boxisizing: border-box;padding: 15px'><h5 style='color: gray'>Fastest Lap</h5><h3>{formatted_time}</h3></div>", unsafe_allow_html=True)

with col3:
    st.markdown(f"<div style='width: 200px;height: 150px;background-color: black;border-radius: 20px;boxisizing: border-box;padding: 15px'><h5 style='color: gray'>Pit stops</h5><h3>{session.laps["PitOutTime"].notna().sum()}</h3></div>", unsafe_allow_html=True)


st.text("")
tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Driver Comparison", "Season Trends", "Predictions"])

with tab1:
    col1, col2  = st.columns([7, 3])
    with col1: 
        laps = session.laps.pick_quicklaps()   # filters out slow/outlier laps (pit laps, safety car, etc.)
        lap_summary = laps.groupby("Driver")["LapTime"].min().reset_index()
        lap_summary["LapTimeSeconds"] = lap_summary["LapTime"].dt.total_seconds()
        
        chart = (
            alt.Chart(lap_summary)
            .mark_line(point=True, color="#E10600", strokeWidth=3)
            .encode(
                x=alt.X("Driver", sort="-y", axis=alt.Axis(labelAngle=0)),
                y=alt.Y("LapTimeSeconds", scale=alt.Scale(zero=False), title="Fastest Lap (s)"),
                tooltip=["Driver", "LapTimeSeconds"]
            )
            .properties(height=400)
            .interactive()
        )

        st.altair_chart(chart, use_container_width=True)

    with col2:
        st.markdown(
            "<h5 style='color: gray; margin-bottom: 4px;'>Tire Strategy</h5>",
            unsafe_allow_html=True
        )

        laps = session.laps

        stints = (
            laps.groupby(["Driver", "Stint", "Compound"])
            .agg(
                StartLap=("LapNumber", "min"),
                EndLap=("LapNumber", "max"),
                LapCount=("LapNumber", "count")
            )
            .reset_index()
        )

        compound_colors = {
            "SOFT": "#DA291C",
            "MEDIUM": "#FFD12E",
            "HARD": "#F0F0F0",
            "INTERMEDIATE": "#43B02A",
            "WET": "#0067AD"
        }

        tire_chart = (
            alt.Chart(stints)
            .mark_bar()
            .encode(
                x=alt.X("StartLap", title="Lap"),
                x2="EndLap",
                y=alt.Y("Driver", sort=None, title=None),
                color=alt.Color(
                    "Compound",
                    scale=alt.Scale(
                        domain=list(compound_colors.keys()),
                        range=list(compound_colors.values())
                    ),
                    legend=alt.Legend(title="Compound", orient="bottom")
                ),
                tooltip=["Driver", "Compound", "StartLap", "EndLap", "LapCount"]
            )
            .properties(height=400)
        )

        st.altair_chart(tire_chart, use_container_width=True)

with tab2:
    pass

st.divider()