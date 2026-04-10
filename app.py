import streamlit as st
import pandas as pd
import requests
import plotly.express as px

# Dashboard Setup
st.set_page_config(page_title="Luggage Dashboard", layout="wide")
st.title("Business Intelligence: Luggage 🧳")

# Fetch Data
@st.cache_data
def load_data():
    try:
        brands = requests.get("http://127.0.0.1:8000/api/brands").json()
        products = requests.get("http://127.0.0.1:8000/api/products").json()
        return pd.DataFrame(brands), pd.DataFrame(products)
    except:
        return pd.DataFrame(), pd.DataFrame()

df_brands, df_prods = load_data()

# Sidebar
st.sidebar.header("Filters")
selected_brands = st.sidebar.multiselect("Pick Brands", df_prods["Brand"].unique() if not df_prods.empty else [])

# Main View
if not df_brands.empty:
    st.header("Strategic Insights")
    if st.button("Generate Insights"):
        with st.spinner("Checking with AI..."):
            insights = requests.get("http://127.0.0.1:8000/api/agent-insights").json()
            for c in insights["conclusions"]:
                st.info(c)

    st.divider()

    # Visuals
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(df_brands, x="brand", y="avg_price", title="Price Comparison")
        st.plotly_chart(fig)
    
    with col2:
        st.write("Brand Summary")
        st.table(df_brands)

    st.divider()
    
    # Drilldown
    st.header("Product Search")
    pick = st.selectbox("Select Product", df_prods["Title"].tolist())
    if pick:
        p_row = df_prods[df_prods["Title"] == pick].iloc[0]
        st.json(p_row.to_dict())

else:
    st.error("Server is offline. Run 'python main.py' first!")
