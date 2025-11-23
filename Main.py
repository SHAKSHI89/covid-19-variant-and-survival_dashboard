import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pathlib import Path

st.title("Covid-19 Variants Survival Data Analysis")

# Load data
data_path = Path("surv_variants.csv")
df = pd.read_csv(data_path)


# 1. Bar Chart:  Variant Counts
variant_counts = df['variant'].value_counts().reset_index()
variant_counts.columns = ['variant', 'count']
fig = px.bar(variant_counts, x='variant', y='count', labels={'variant':'Variant', 'count':'Count'}, title='Variant Counts')
st.plotly_chart(fig)


# 2. Pie Chart: Variant Distribution
fig = px.pie(df, names='variant', title='Variant Distribution')
st.plotly_chart(fig)


# 3. Line Chart:  Total Cases Over Time (by censure_date)
df_sorted = df.sort_values('censure_date')
fig = px.line(df_sorted, x='censure_date', y='total_cases', color='variant', title='Total Cases Over Time by Variant')
st.plotly_chart(fig)


# 4. Scatter Plot: Total Cases vs. Total Deaths
fig = px.scatter(df, x='total_cases', y='total_deaths', color='variant', title='Total Cases vs. Total Deaths by Variant')
st.plotly_chart(fig)


# 5. Histogram:  Total Cases Distribution
fig = px.histogram(df, x='total_cases', nbins=30, title='Total Cases Distribution')
st.plotly_chart(fig)


# 6. Box Plot:  Mortality Rate by Variant
fig = px.box(df, x='variant', y='mortality_rate', title='Mortality Rate by Variant')
st.plotly_chart(fig)


# 7. Area Chart:  Cumulative Total Cases Over Time
df_sorted['cumulative_cases'] = df_sorted['total_cases'].cumsum()
fig = px.area(df_sorted, x='censure_date', y='cumulative_cases', title='Cumulative Total Cases Over Time')
st.plotly_chart(fig)


# 8. Treemap:  Total Cases by Country and Variant
fig = px.treemap(df, path=['Country', 'variant'], values='total_cases', title='Total Cases by Country and Variant')
st.plotly_chart(fig)


# 9. Sunburst Chart: Total Deaths by Country and Variant
fig = px.sunburst(df, path=['Country', 'variant'], values='total_deaths', title='Total Deaths by Country and Variant')
st.plotly_chart(fig)


# 10. Animated Line Chart:  Total Cases Over Time by Variant
fig = px.line(df_sorted, x='censure_date', y='total_cases', color='variant', title='Total Cases Over Time by Variant', animation_frame='variant')
st.plotly_chart(fig)


# 11. Bar Chart: Total Deaths by Country
country_deaths = df.groupby('Country')['total_deaths'].sum().reset_index()
fig = px.bar(country_deaths, x='Country', y='total_deaths', title='Total Deaths by Country')
st.plotly_chart(fig)


# 12. Box Plot: Growth Rate by Variant
fig = px.box(df, x='variant', y='growth_rate', title='Growth Rate by Variant')
st.plotly_chart(fig)


# 13. Scatter Plot: Duration vs. Total Cases
fig = px.scatter(df, x='duration', y='total_cases', color='variant', title='Duration vs. Total Cases by Variant')
st.plotly_chart(fig)


# 14. Histogram: Mortality Rate Distribution
fig = px.histogram(df, x='mortality_rate', nbins=30, title='Mortality Rate Distribution')
st.plotly_chart(fig)


# 15. Area Chart: Cumulative Total Deaths Over Time
df_sorted['cumulative_deaths'] = df_sorted['total_deaths'].cumsum()
fig = px.area(df_sorted, x='censure_date', y='cumulative_deaths', title='Cumulative Total Deaths Over Time')
st.plotly_chart(fig)


# 16. Treemap: Total Deaths by Country and Variant
fig = px.treemap(df, path=['Country', 'variant'], values='total_deaths', title='Total Deaths by Country and Variant')
st.plotly_chart(fig)