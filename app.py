import streamlit as st
import pandas as pd

st.title("AI-Powered OLAP Assistant")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/global_retail_sales.csv")
    return df

df = load_data()

st.subheader("Dataset Preview")
st.write("Rows & Columns:", df.shape)
st.dataframe(df.head(20))

st.divider()

st.header("OLAP Operations")

# GROUP & SUMMARIZE
if st.button("1. Total revenue by region"):
    result = df.groupby("region", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    st.subheader("Total Revenue by Region")
    st.dataframe(result)

# SLICE
if st.button("2. Show only 2024 data"):
    result = df[df["year"] == 2024]
    st.subheader("Only 2024 Transactions")
    st.dataframe(result.head(50))

# DICE
if st.button("3. Electronics sales in Europe"):
    result = df[(df["category"] == "Electronics") & (df["region"] == "Europe")]
    result = result.groupby("country", as_index=False)["revenue"].sum()
    st.subheader("Electronics Revenue in Europe")
    st.dataframe(result)

# DRILL DOWN
if st.button("4. 2024 revenue by quarter"):
    result = df[df["year"] == 2024]
    result = result.groupby("quarter", as_index=False)["revenue"].sum()
    st.subheader("2024 Revenue by Quarter")
    st.dataframe(result)

# COMPARE
if st.button("5. Compare 2023 vs 2024 revenue by region"):
    result = df[df["year"].isin([2023, 2024])]
    pivot = result.groupby(["region","year"], as_index=False)["revenue"].sum()
    pivot = pivot.pivot(index="region", columns="year", values="revenue").fillna(0).reset_index()
    st.subheader("Comparison 2023 vs 2024")
    st.dataframe(pivot)

st.divider()
st.success("OLAP Assistant ready for analysis")