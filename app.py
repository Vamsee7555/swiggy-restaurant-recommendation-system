import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Swiggy Restaurant Recommendation",
    page_icon="🍔",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("Data/cleaned_data.csv")

df = load_data()

st.title("🍔 Swiggy Restaurant Recommendation System")

st.write(
    "Get restaurant recommendations based on city, cuisine, rating and budget."
)

# Sidebar
st.sidebar.header("User Preferences")

cities = sorted(df["city"].dropna().unique())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

city_data = df[df["city"] == selected_city]

cuisine_options = sorted(
    city_data["cuisine"]
    .astype(str)
    .unique()
)

selected_cuisine = st.sidebar.selectbox(
    "Select Cuisine",
    cuisine_options
)

min_rating = st.sidebar.slider(
    "Minimum Rating",
    1.0,
    5.0,
    4.0
)

max_cost = st.sidebar.slider(
    "Maximum Cost",
    100,
    5000,
    1000
)

top_n = st.sidebar.slider(
    "Number of Recommendations",
    5,
    20,
    10
)

if st.sidebar.button("Recommend"):

    result = city_data[
        (
            city_data["cuisine"]
            .astype(str)
            .str.contains(
                selected_cuisine,
                case=False,
                na=False
            )
        )
        &
        (city_data["rating"] >= min_rating)
        &
        (city_data["cost"] <= max_cost)
    ]

    result = result.sort_values(
        by=["rating", "rating_count"],
        ascending=False
    )

    if len(result) == 0:
        st.warning("No restaurants found.")
    else:

        st.success(
            f"{len(result)} matching restaurants found."
        )

        display_cols = [
            "name",
            "city",
            "cuisine",
            "rating",
            "rating_count",
            "cost",
            "address"
        ]

        available_cols = [
            c for c in display_cols
            if c in result.columns
        ]

        st.dataframe(
            result[available_cols].head(top_n),
            use_container_width=True
        )

# Dataset Metrics
st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Restaurants",
        len(df)
    )

with col2:
    st.metric(
        "Cities",
        df["city"].nunique()
    )

with col3:
    st.metric(
        "Cuisine Types",
        df["cuisine"].nunique()
    )

# Show raw data
with st.expander("View Dataset"):
    st.dataframe(df.head(100))