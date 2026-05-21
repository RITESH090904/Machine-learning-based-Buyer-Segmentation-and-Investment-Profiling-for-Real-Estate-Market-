
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Buyer Segmentation Dashboard", layout="wide")

df = pd.read_csv("clients.csv")

st.title("Buyer Segmentation Dashboard")

st.subheader("Buyer Segmentation Overview")

cluster_counts = df['Buyer_Type'].value_counts().reset_index()
cluster_counts.columns = ['Buyer_Type', 'Count']

fig1 = px.pie(
    cluster_counts,
    names='Buyer_Type',
    values='Count',
    title='Cluster Distribution'
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("Investor Behavior Dashboard")

fig2 = px.box(
    df,
    x='Buyer_Type',
    y='satisfaction_score',
    color='Buyer_Type',
    title='Investment Patterns by Cluster'
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Geographic Buyer Analysis")

fig3 = px.histogram(
    df,
    x='region',
    color='Buyer_Type',
    barmode='group',
    title='Buyer Segments by Region'
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Segment Insights Panel")

insights = df.groupby('Buyer_Type').describe()

st.dataframe(insights)
