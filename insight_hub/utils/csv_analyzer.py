import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

import pandas as pd
import numpy as np
import json
from core.settings import BASE_DIR

def analyze_csv(file_path):
    try:
        df = pd.read_csv(file_path)

        analysis = {
            "columns": {},
            "suggested_charts": []
        }

        for col in df.columns:
            series = df[col]
            dtype = str(series.dtype)

            column_info = {
                "type": dtype,
                "num_unique": int(series.nunique()),
                "sample_values": series.dropna().unique()[:5].tolist()
            }

            if pd.api.types.is_numeric_dtype(series):
                column_info["min"] = float(series.min())
                column_info["max"] = float(series.max())
                column_info["mean"] = float(series.mean())

            elif pd.api.types.is_datetime64_any_dtype(series):
                column_info["min_date"] = str(series.min())
                column_info["max_date"] = str(series.max())

            elif pd.api.types.is_object_dtype(series):
                try:
                    pd.to_datetime(series)
                    column_info["type"] = "datetime"
                except Exception:
                    pass

            analysis["columns"][col] = column_info

        numeric_cols = [col for col in df.columns if pd.api.types.is_numeric_dtype(df[col])]
        categorical_cols = [col for col in df.columns if df[col].dtype == 'object']

        for x in categorical_cols:
            for y in numeric_cols:
                analysis["suggested_charts"].append({
                    "x": x,
                    "y": y,
                    "type": ["bar", "box", "violin"]
                })

        for i in range(len(numeric_cols)):
            for j in range(i + 1, len(numeric_cols)):
                analysis["suggested_charts"].append({
                    "x": numeric_cols[i],
                    "y": numeric_cols[j],
                    "type": ["scatter", "line"]
                })

        return analysis

    except Exception as e:
        return {"error": str(e)}

file_path = os. path.join(BASE_DIR,"test_datas/monthly_sales_data.csv")
data_summary = analyze_csv(file_path)

with open('test_datas/test1.json', 'w') as f:
    json.dump(data_summary, f, indent=4)