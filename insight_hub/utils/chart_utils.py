# chart_utils.py
import pandas as pd

def generate_line_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "line",
        "column":y_column
    }

def generate_bar_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "bar",
        "column":y_column
    }

def generate_scatter_chart(df, y_column,x_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "scatter",
        "column":y_column
    }

def generate_pie_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "pie",
        "column":y_column
    }

# Chart type → function map
chart_function_map = {
    "line": generate_line_chart,
    "bar": generate_bar_chart,
    "pie": generate_pie_chart,
    "scatter": generate_scatter_chart,
}
