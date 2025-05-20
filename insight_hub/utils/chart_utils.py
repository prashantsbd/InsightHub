# chart_utils.py
import pandas as pd

def generate_line_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "line"
    }

def generate_bar_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "bar"
    }

def generate_scatter_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "scatter"
    }

def generate_pie_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "pie"
    }

# Chart type → function map
chart_function_map = {
    "line": generate_line_chart,
    "bar": generate_bar_chart,
    "pie": generate_pie_chart,
    "scatter": generate_scatter_chart,
}
