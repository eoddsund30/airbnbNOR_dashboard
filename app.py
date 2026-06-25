import streamlit as st
import pandas as pd
import altair as alt

st.title("Norway Airbnb Dashboard")

df = pd.read_csv("listings.csv")

neighborhood_selection = alt.selection_point(fields=['neighbourhood'], empty='all')

chart1 = alt.Chart(df.dropna(subset=['price'])).mark_bar().encode(
    y=alt.Y('neighbourhood:N', sort='-x', title='Neighborhood'),
    x=alt.X('mean(price):Q', title='Average Price (NOK)'),
    color=alt.condition(neighborhood_selection, alt.value('steelblue'), alt.value('lightgray'))
).add_params(
    neighborhood_selection
).properties(
    title='Average Airbnb Price by Neighborhood',
    width=700,
    height=500
)

chart2 = alt.Chart(df.dropna(subset=['price'])).mark_bar().encode(
    x=alt.X('room_type:N', title='Room Type'),
    y=alt.Y('mean(price):Q', title='Average Price'),
    color='room_type:N'
).properties(
    title="Average Price by Room Type",
    width=700,
    height=400
)

st.subheader("Zoom Controls")

price_range = st.slider(
    "Price range (NOK)",
    int(df["price"].min()),
    int(df["price"].max()),
    (0, 30000)
)

reviews_range = st.slider(
    "Number of reviews",
    int(df["number_of_reviews"].min()),
    int(df["number_of_reviews"].max()),
    (0, 500)
)

zoom_df = df[
    (df["price"].between(price_range[0], price_range[1])) &
    (df["number_of_reviews"].between(reviews_range[0], reviews_range[1]))
]

chart3 = alt.Chart(zoom_df.dropna(subset=['price', 'number_of_reviews'])).mark_circle(size=60).encode(
    x=alt.X(
        'number_of_reviews:Q',
        title='Number of Reviews'
    ),
    y=alt.Y(
        'price:Q',
        title='Price (NOK)'
    ),
    color='neighbourhood:N',
    tooltip=['name:N', 'price:Q', 'neighbourhood:N']
).properties(
    title="Price vs Reviews (Zoomable)",
    width=700,
    height=400
)

st.altair_chart(chart1, use_container_width=True)
st.altair_chart(chart2, use_container_width=True)
st.altair_chart(chart3, use_container_width=True)