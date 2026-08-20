import streamlit as st
import pandas as pd


def render_chart(df, chart_type="line"):
    if df.empty:
        st.info("No data available for chart.")
        return
    if chart_type == "line":
        st.line_chart(df)
    elif chart_type == "bar":
        st.bar_chart(df)
