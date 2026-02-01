# Path: src/dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# 1. Page Configuration
st.set_page_config(page_title="Digital Divide Dashboard", layout="wide")

st.title("🎓 Digital Divide & Education Impact Dashboard")
st.markdown("""
**Project Goal:** Analyzing how technology access (SDG 10) affects student performance (SDG 4) in Lebanon.
*Data Source: Synthetic Simulation Engine*
""")
st.markdown("---")

# 2. Load Data
@st.cache_data
def load_data():
    # Verify correct path
    file_path = 'data/raw/digital_divide_v1.csv'
    if not os.path.exists(file_path):
        st.error("❌ Data file not found! Please run 'data_engine.py' first.")
        return None
    
    df = pd.read_csv(file_path)
    # Simple cleaning for display purposes
    df['Device_Type'] = df['Device_Type'].fillna('No Device')
    return df

df = load_data()

if df is not None:
    # 3. Sidebar Filters
    st.sidebar.header("🔍 Filter Data")
    
    selected_location = st.sidebar.multiselect(
        "Select Region:",
        options=df['Location'].unique(),
        default=df['Location'].unique()
    )
    
    selected_internet = st.sidebar.multiselect(
        "Select Internet Type:",
        options=df['Internet_Type'].unique(),
        default=df['Internet_Type'].unique()
    )

    # Apply Filters
    df_filtered = df[
        (df['Location'].isin(selected_location)) &
        (df['Internet_Type'].isin(selected_internet))
    ]

    # 4. Key Performance Indicators (KPIs)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", df_filtered.shape[0])
    col2.metric("Average Grade", f"{df_filtered['Final_Grade'].mean():.2f}")
    
    # Calculate Pass Rate
    pass_count = df_filtered[df_filtered['Final_Grade'] >= 50].shape[0]
    total_count = df_filtered.shape[0]
    pass_rate = (pass_count / total_count * 100) if total_count > 0 else 0
    
    col3.metric("Pass Rate", f"{pass_rate:.1f}%")

    st.markdown("---")

    # 5. Interactive Charts (Plotly)
    
    # Row 1
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("📍 Grade Distribution by Location")
        fig_box = px.box(df_filtered, x="Location", y="Final_Grade", color="Location", 
                         title="Does Location Affect Grades?")
        st.plotly_chart(fig_box, use_container_width=True)

    with c2:
        st.subheader("📶 Internet Speed Impact")
        # Calculate mean grade per internet type
        avg_internet = df_filtered.groupby('Internet_Type')['Final_Grade'].mean().reset_index()
        fig_bar = px.bar(avg_internet, x="Internet_Type", y="Final_Grade", color="Internet_Type",
                         title="Average Grade vs. Internet Type")
        fig_bar.update_yaxes(range=[0, 100])
        st.plotly_chart(fig_bar, use_container_width=True)

    # Row 2
    st.subheader("⚡ Electricity & Performance Correlation")
    fig_scatter = px.scatter(df_filtered, x="Electricity_Hours", y="Final_Grade", 
                             color="Device_Type", size="Final_Grade", hover_data=['Student_ID'],
                             title="More Electricity = Higher Grades?")
    st.plotly_chart(fig_scatter, use_container_width=True)

    # Show Raw Data Option
    if st.checkbox("Show Raw Data"):
        st.dataframe(df_filtered)