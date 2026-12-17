import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:  # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)

# exercise: slider filter on a numeric column
number_columns = [
    c for c in df.select_dtypes(include="number").columns if c != "row_id"
]
if number_columns and not df.empty:
    filter_col = st.selectbox("Filter numeric column above", number_columns)
    series = pd.to_numeric(df[filter_col], errors="coerce").dropna()
    if not series.empty:
        min_val = float(series.min())
        max_val = float(series.max())
        if min_val < max_val:
            min_threshold = st.slider(
                f"Minimum {filter_col}",
                min_value=min_val,
                max_value=max_val,
                value=min_val,
            )
            df = df[pd.to_numeric(df[filter_col], errors="coerce") >= min_threshold]

# sort
if not df.empty:
    sort_column = st.selectbox("Sort by", df.columns)
    largest_first = st.checkbox("Largest first", value=True)
    df = df.sort_values(sort_column, ascending=not largest_first)

if "stars" in df.columns and not df.empty:
    top_stars = pd.to_numeric(df["stars"], errors="coerce").max()
    st.caption(f"Showing {len(df)} of {count_records(conn)} rows | Highest stars in view: {int(top_stars) if pd.notna(top_stars) else 0}")
else:
    st.caption(f"Showing {len(df)} of {count_records(conn)} rows")

column_config = {}
if "github_url" in df.columns:
    column_config["github_url"] = st.column_config.LinkColumn(
        "github_url",
        display_text="Open repo",
    )

st.dataframe(df, hide_index=True, column_config=column_config)

st.download_button(
    "Download filtered data as CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="python_repos_filtered.csv",
    mime="text/csv",
)

conn.close()
