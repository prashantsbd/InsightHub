import pandas as pd

def _stringify_counts(counts, x_column, chart_type):
    return {
        "labels": [str(label) for label in counts.index.tolist()],
        "data": counts.values.tolist(),
        "type": chart_type,
        "column": x_column
    }

def generate_line_chart(df, x_column):
    counts = df[x_column].value_counts()
    return _stringify_counts(counts, x_column, "line")

def generate_bar_chart(df, x_column):
    counts = df[x_column].value_counts()
    return _stringify_counts(counts, x_column, "bar")

def generate_scatter_chart(df, x_column):
    counts = df[x_column].value_counts()
    return _stringify_counts(counts, x_column, "scatter")

def generate_pie_chart(df, x_column):
    counts = df[x_column].value_counts()
    return _stringify_counts(counts, x_column, "pie")

# Chart type → function map
chart_function_map = {
    "line": generate_line_chart,
    "bar": generate_bar_chart,
    "pie": generate_pie_chart,
    "scatter": generate_scatter_chart,
}
