import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# Convert columns that are mostly numeric (e.g. stars, forks, issues)
for col in df.columns:
    if col != "row_id" and not pd.api.types.is_numeric_dtype(df[col]):
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0 and converted.notna().sum() >= len(df) * 0.5:
            df[col] = converted

text_columns = [c for c in df.select_dtypes(exclude="number").columns if c != "row_id"]
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

if not text_columns or not number_columns:
    st.warning("Need at least one text column and one numeric column to display charts.")
    st.stop()

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# Filter safely using string labels
cat_series = df[category].fillna("(None)").astype(str)
choices = sorted(cat_series.unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)

filtered = df.copy()
filtered["_cat"] = cat_series
filtered = filtered[filtered["_cat"].isin(chosen)].dropna(subset=[value])

if filtered.empty:
    st.warning("No rows match these filters.")
    st.stop()

# Headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(filtered))
c2.metric(f"Average {value}", round(filtered[value].mean(), 2))
c3.metric(f"Highest {value}", filtered[value].max())

# Group summary
group_means = filtered.groupby("_cat")[value].mean()
top_category = group_means.idxmax()
top_average = round(group_means.max(), 2)
st.info(f"**Highest average {value}:** **{top_category}** ({top_average})")

# Charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(filtered["_cat"].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(group_means)

st.subheader(f"Every row: {value}")
st.line_chart(filtered[value].reset_index(drop=True))

if "name" in filtered.columns and value in filtered.columns:
    st.subheader(f"Top 10 repositories by {value}")
    top_cols = [c for c in ["name", "language", value, "github_url"] if c in filtered.columns]
    top_df = filtered.sort_values(value, ascending=False)[top_cols].head(10)
    st.dataframe(top_df, hide_index=True)