import streamlit as st
import plotly.express as px

st.set_page_config(layout="wide")

col1, col2, col3 = st.columns([5, 5, 20])

with col3:
    st.title("Streamlit Demo")


year_col, continent_col, log_x_col = st.columns([5, 5, 5])
topn_col, metric_col, minpop_col, points_col, nbins_col = st.columns([5, 5, 5, 5, 5])

with year_col:
    year_choice = st.slider(
        "Select Year",
        min_value=1952,
        max_value=2007,
        value=2007,
        step=5
    )

with log_x_col:
    log_x = st.checkbox("Log X-axis")

with continent_col:
    continent_choice = st.selectbox(
        "Select Continent",
        options=["All", "Asia", "Europe", "Africa", "Americas", "Oceania"]
    )

# Controles adicionales
with topn_col:
    top_n = st.slider(
        "Top N (Bar)",
        min_value=5,
        max_value=25,
        value=10,
        step=1
    )

with metric_col:
    bar_metric = st.selectbox(
        "Bar Metric",
        options=["gdpPercap", "lifeExp", "pop"]
    )

with minpop_col:
    min_pop = st.number_input(
        "Min Population",
        min_value=0,
        value=0,
        step=1000000
    )

with points_col:
    show_points = st.checkbox("Show Box Points", value=True)

with nbins_col:
    hist_bins = st.slider(
        "Histogram Bins",
        min_value=5,
        max_value=50,
        value=20,
        step=1
    )

# Cargar datos

data = px.data.gapminder()

# Filtrar datos según las selecciones del usuario
filtered_data = data[data["year"] == year_choice]

if continent_choice != "All":
    filtered_data = filtered_data[filtered_data["continent"] == continent_choice]

if min_pop > 0:
    filtered_data = filtered_data[filtered_data["pop"] >= min_pop]

tabs = st.tabs(
    [
        "Scatter",
        "Line",
        "Bar",
        "Box",
        "Histogram",
    ]
)

with tabs[0]:
    fig = px.scatter(
        filtered_data,
        x="gdpPercap",
        y="lifeExp",
        size="pop",
        color="continent",
        hover_name="country",
        log_x=log_x,
        size_max=60,
        title=f"Life Expectancy vs GDP per Capita in {year_choice}",
    )

    fig.update_layout(
        xaxis_title="GDP per Capita",
        yaxis_title="Life Expectancy",
        legend_title="Continent",
        title_x=0.5,
    )

    st.plotly_chart(fig, use_container_width=True)

with tabs[1]:
    line_data = data
    if continent_choice != "All":
        line_data = line_data[line_data["continent"] == continent_choice]

    fig = px.line(
        line_data,
        x="year",
        y="lifeExp",
        color="continent",
        line_group="country",
        hover_name="country",
        title="Life Expectancy Over Time",
    )

    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Life Expectancy",
        legend_title="Continent",
        title_x=0.5,
    )

    st.plotly_chart(fig, use_container_width=True)

with tabs[2]:
    bar_data = filtered_data.sort_values(bar_metric, ascending=False).head(top_n)

    fig = px.bar(
        bar_data,
        x="country",
        y=bar_metric,
        color="continent",
        title=f"Top {top_n} by {bar_metric} in {year_choice}",
    )

    fig.update_layout(
        xaxis_title="Country",
        yaxis_title=bar_metric,
        legend_title="Continent",
        title_x=0.5,
    )

    st.plotly_chart(fig, use_container_width=True)

with tabs[3]:
    box_data = filtered_data

    fig = px.box(
        box_data,
        x="continent",
        y="lifeExp",
        color="continent",
        points="all" if show_points else False,
        title=f"Life Expectancy Distribution by Continent in {year_choice}",
    )

    fig.update_layout(
        xaxis_title="Continent",
        yaxis_title="Life Expectancy",
        showlegend=False,
        title_x=0.5,
    )

    st.plotly_chart(fig, use_container_width=True)

with tabs[4]:
    hist_data = filtered_data

    fig = px.histogram(
        hist_data,
        x="lifeExp",
        color="continent",
        nbins=hist_bins,
        title=f"Life Expectancy Histogram in {year_choice}",
    )

    fig.update_layout(
        xaxis_title="Life Expectancy",
        yaxis_title="Count",
        legend_title="Continent",
        title_x=0.5,
    )

    st.plotly_chart(fig, use_container_width=True)
