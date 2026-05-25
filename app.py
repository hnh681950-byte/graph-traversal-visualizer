import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Logistics Dashboard",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #0d0d0d;
    color: white;
}

/* REMOVE STREAMLIT DEFAULT HEADER */

header {
    visibility: hidden;
}

/* HEADER */

.header-container {

    background: linear-gradient(
        90deg,
        #050505,
        #1a001f,
        #ff4da6
    );

    padding: 28px;

    border-radius: 18px;

    margin-bottom: 18px;

    box-shadow:
        0px 0px 25px rgba(255, 77, 166, 0.35);

}

/* HEADER TITLE */

.header-title {

    font-size: 42px;

    font-weight: bold;

    color: white;

    letter-spacing: 1px;
}

/* HEADER SUBTITLE */

.header-sub {

    color: #ffd1e8;

    font-size: 16px;

    margin-top: 8px;
}

/* YEAR FILTER */

.year-box {

    background-color: #141414;

    padding: 18px;

    border-radius: 14px;

    margin-bottom: 20px;

    box-shadow:
        0px 0px 12px rgba(255, 77, 166, 0.18);
}

/* KPI CARD */

.kpi-card {

    background: linear-gradient(
        145deg,
        #111111,
        #ff4da6
    );

    padding: 24px;

    border-radius: 18px;

    text-align: center;

    box-shadow:
        0px 0px 18px rgba(255, 77, 166, 0.25);

    margin-bottom: 18px;
}

/* KPI TITLE */

.kpi-title {

    color: white;

    font-size: 18px;

    margin-bottom: 10px;
}

/* KPI VALUE */

.kpi-value {

    color: white;

    font-size: 34px;

    font-weight: bold;
}

/* SECTION TITLE */

.section-title {

    color: #ff4da6;

    font-size: 24px;

    font-weight: bold;

    margin-top: 15px;

    margin-bottom: 15px;
}

/* DATAFRAME */

[data-testid="stDataFrame"] {

    border-radius: 12px;

    overflow: hidden;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.markdown("""
<style>

/* TITLE STYLE */

.main-title {
    font-size: 45px;
    font-weight: bold;
    color: white;
    margin-bottom: 5px;
}

/* SUBTITLE STYLE */

.sub-title {
    font-size: 20px;
    color: #ff4da6;
    margin-bottom: 30px;
}

/* YEAR SECTION */

.year-heading {
    font-size: 24px;
    color: white;
    margin-top: 20px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# TITLE

st.markdown(
    '<div class="main-title"> Logistics Analysis Dashboard</div>',
    unsafe_allow_html=True
)

# SUBTITLE

st.markdown(
    '<div class="sub-title">Data Analysis and Visualization | CSE | 2026</div>',
    unsafe_allow_html=True
)


# ---------------------------------------------------
# YEAR FILTER
# ---------------------------------------------------

st.markdown("""
<div class="year-box">
    <h3 style="color:white;">
          Logistics Performance Analysis
    </h3>
</div>
""", 
    unsafe_allow_html=True
    )

selected_year = st.radio(

    "Select Logistics Year",

    [
        "2020",
        "2021",
        "2022",
        "2023",
        "2024",
        "2025",
        "2026"
    ],

    horizontal=True,

    key="year_selector"
)

st.markdown(
    f"""
    <h3 style="color:#ff4da6;">
         Current Logistics Report — {selected_year}
    </h3>
    """,

    unsafe_allow_html=True
)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

df = pd.read_csv("logistics_data.csv")

# ---------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------

total_orders = len(df)

delayed_orders = len(
    df[df['Delivery_Status'] == 'Delayed']
)

on_time_orders = len(
    df[df['Delivery_Status'] == 'On Time']
)

avg_cost = round(df['Cost'].mean(), 2)

avg_time = round(df['Delivery_Time'].mean(), 2)

# ---------------------------------------------------
# KPI ROW
# ---------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Total Orders</div>
        <div class="kpi-value">{total_orders}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Delayed Orders</div>
        <div class="kpi-value">{delayed_orders}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">On-Time Deliveries</div>
        <div class="kpi-value">{on_time_orders}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Cost</div>
        <div class="kpi-value">₹{avg_cost}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# CHART SECTION TITLE
# ---------------------------------------------------

st.markdown(
    """
    <div class="section-title">
        📈 Logistics Performance Analytics
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------
# CHART ROW 1
# ---------------------------------------------------

left, right = st.columns(2)

# PIE CHART

with left:

    pie_chart = px.pie(
        df,
        names='Delivery_Status',
        hole=0.55,

        color_discrete_sequence=[
            "#ff4da6",
            "#1a1a1a"
        ]
    )

    pie_chart.update_layout(

        title="Delivery Status Distribution",

        paper_bgcolor="#141414",

        plot_bgcolor="#141414",

        font_color="white",

        title_font_color="#ff4da6"
    )

    st.plotly_chart(
        pie_chart,
        use_container_width=True
    )

# BAR CHART

with right:

    bar_chart = px.bar(
        df,
        x='Region',
        y='Cost',
        color='Delivery_Status',

        barmode='group',

        color_discrete_sequence=[
            "#ff4da6",
            "#2b2b2b"
        ]
    )

    bar_chart.update_layout(

        title="Regional Transportation Cost",

        paper_bgcolor="#141414",

        plot_bgcolor="#141414",

        font_color="white",

        title_font_color="#ff4da6",

        xaxis=dict(showgrid=False),

        yaxis=dict(gridcolor="#333333")
    )

    st.plotly_chart(
        bar_chart,
        use_container_width=True
    )

# ---------------------------------------------------
# LINE GRAPH
# ---------------------------------------------------

line_chart = px.line(
    df,
    x='Region',
    y='Delivery_Time',

    markers=True
)

line_chart.update_traces(

    line=dict(
        color="#ff4da6",
        width=5
    ),

    marker=dict(
        size=12,
        color="white",

        line=dict(
            width=3,
            color="#ff4da6"
        )
    )
)

line_chart.update_layout(

    title="Delivery Time Analysis",

    paper_bgcolor="#141414",

    plot_bgcolor="#141414",

    font_color="white",

    title_font_color="#ff4da6",

    xaxis=dict(
        showgrid=False
    ),

    yaxis=dict(
        gridcolor="#333333"
    )
)

st.plotly_chart(
    line_chart,
    use_container_width=True
)

# ---------------------------------------------------
# SECOND GRAPH ROW
# ---------------------------------------------------

left2, right2 = st.columns(2)

# REGION DELIVERY COUNT

with left2:

    region_chart = px.histogram(
        df,
        x='Region',

        color='Delivery_Status',

        color_discrete_sequence=[
            "#ff4da6",
            "#1a1a1a"
        ]
    )

    region_chart.update_layout(

        title="Orders by Region",

        paper_bgcolor="#141414",

        plot_bgcolor="#141414",

        font_color="white",

        title_font_color="#ff4da6"
    )

    st.plotly_chart(
        region_chart,
        use_container_width=True
    )

# COST DISTRIBUTION

with right2:

    scatter_chart = px.scatter(
        df,
        x='Cost',
        y='Delivery_Time',

        color='Delivery_Status',

        size='Cost',

        color_discrete_sequence=[
            "#ff4da6",
            "#1a1a1a"
        ]
    )

    scatter_chart.update_layout(

        title="Cost vs Delivery Time",

        paper_bgcolor="#141414",

        plot_bgcolor="#141414",

        font_color="white",

        title_font_color="#ff4da6"
    )

    st.plotly_chart(
        scatter_chart,
        use_container_width=True
    )

# ---------------------------------------------------
# DATASET SECTION
# ---------------------------------------------------

st.markdown(
    """
    <div class="section-title">
        📦 Logistics Dataset
    </div>
    """,
    unsafe_allow_html=True
)

st.dataframe(df)