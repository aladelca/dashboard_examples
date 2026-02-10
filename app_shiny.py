from shiny import App, ui, render
import pandas as pd
from gapminder import gapminder
from plotnine import (
    ggplot,
    aes,
    geom_point,
    geom_line,
    geom_bar,
    geom_boxplot,
    geom_histogram,
    geom_density,
    labs,
    theme_minimal,
)


data = gapminder.copy()


app_ui = ui.page_fluid(
    ui.h2("Gapminder Dashboard (Shiny for Python + ggplot2/plotnine)"),
    ui.layout_sidebar(
        ui.sidebar(
            ui.input_slider("year", "Year", min=1952, max=2007, value=2007, step=5),
            ui.input_select(
                "continent",
                "Continent",
                choices=["All", "Asia", "Europe", "Africa", "Americas", "Oceania"],
                selected="All",
            ),
            ui.input_slider("min_pop", "Min Population", min=0, max=200000000, value=0, step=1000000),
            ui.input_select(
                "y_metric",
                "Y Metric",
                choices=["lifeExp", "gdpPercap", "pop"],
                selected="lifeExp",
            ),
            ui.input_slider("top_n", "Top N (Bar)", min=5, max=25, value=10, step=1),
            ui.input_slider("bins", "Histogram Bins", min=5, max=50, value=20, step=1),
        ),
        ui.layout_columns(
            ui.output_plot("plot_scatter"),
            ui.output_plot("plot_line"),
            ui.output_plot("plot_bar"),
            ui.output_plot("plot_box"),
            ui.output_plot("plot_hist"),
            ui.output_plot("plot_density"),
            col_widths=(6, 6, 6, 6, 6, 6),
        ),
    ),
)


def filter_data(year, continent, min_pop):
    df = data.copy()
    if year is not None:
        df = df[df["year"] == year]
    if continent != "All":
        df = df[df["continent"] == continent]
    if min_pop and min_pop > 0:
        df = df[df["pop"] >= min_pop]
    return df


def filter_all_years(continent, min_pop):
    df = data.copy()
    if continent != "All":
        df = df[df["continent"] == continent]
    if min_pop and min_pop > 0:
        df = df[df["pop"] >= min_pop]
    return df


def server(input, output, session):
    @output
    @render.plot
    def plot_scatter():
        df = filter_data(input.year(), input.continent(), input.min_pop())
        return (
            ggplot(df, aes(x="gdpPercap", y=input.y_metric(), color="continent", size="pop"))
            + geom_point(alpha=0.7)
            + labs(title=f"Scatter: {input.y_metric()} vs GDP per Capita ({input.year()})")
            + theme_minimal()
        )

    @output
    @render.plot
    def plot_line():
        df = filter_all_years(input.continent(), input.min_pop())
        return (
            ggplot(df, aes(x="year", y="lifeExp", group="country", color="continent"))
            + geom_line(alpha=0.4)
            + labs(title="Life Expectancy Over Time")
            + theme_minimal()
        )

    @output
    @render.plot
    def plot_bar():
        df = filter_data(input.year(), input.continent(), input.min_pop())
        df = df.sort_values(input.y_metric(), ascending=False).head(int(input.top_n()))
        return (
            ggplot(df, aes(x="country", y=input.y_metric(), fill="continent"))
            + geom_bar(stat="identity")
            + labs(title=f"Top {input.top_n()} by {input.y_metric()} ({input.year()})")
            + theme_minimal()
        )

    @output
    @render.plot
    def plot_box():
        df = filter_data(input.year(), input.continent(), input.min_pop())
        return (
            ggplot(df, aes(x="continent", y="lifeExp", fill="continent"))
            + geom_boxplot()
            + labs(title=f"Life Expectancy by Continent ({input.year()})")
            + theme_minimal()
        )

    @output
    @render.plot
    def plot_hist():
        df = filter_data(input.year(), input.continent(), input.min_pop())
        return (
            ggplot(df, aes(x="lifeExp", fill="continent"))
            + geom_histogram(bins=int(input.bins()), alpha=0.7)
            + labs(title=f"Life Expectancy Histogram ({input.year()})")
            + theme_minimal()
        )

    @output
    @render.plot
    def plot_density():
        df = filter_data(input.year(), input.continent(), input.min_pop())
        return (
            ggplot(df, aes(x="gdpPercap", color="continent", fill="continent"))
            + geom_density(alpha=0.3)
            + labs(title=f"GDP per Capita Density ({input.year()})")
            + theme_minimal()
        )


app = App(app_ui, server)
