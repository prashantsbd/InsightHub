# chart_utils.py
import pandas as pd

def generate_line_chart(df, x_column, y_column):
    return {
        "labels": df[x_column].tolist(),
        "data": df[y_column].tolist(),
        "type": "line"
    }

def generate_bar_chart(df, x_column, y_column):
    return {
        "labels": df[x_column].tolist(),
        # "data": df[y_column].tolist(),
        "type": "bar"
    }

def generate_pie_chart(df, y_column):
    counts = df[y_column].value_counts()
    return {
        "labels": counts.index.tolist(),
        "data": counts.values.tolist(),
        "type": "PieChart"
    }

# Chart type → function map
chart_function_map = {
    "LineChart": generate_line_chart,
    "BarChart": generate_bar_chart,
    "PieChart": generate_pie_chart,
}
