import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="POSEIDON",
    layout="wide"
)

st.title("POSEIDON")
st.subheader(
    "Gulf Observation Intelligence Platform"
)

quality_df = pd.read_csv(
    "data/processed/station_record_counts.csv"
)

st.metric(
    "Stations Evaluated",
    len(quality_df)
)

st.dataframe(
    quality_df.sort_values(
        "records",
        ascending=False
    )
)

st.bar_chart(
    quality_df.set_index("station")["records"]
)