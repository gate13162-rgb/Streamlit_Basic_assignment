import streamlit as st
import pandas as pd

# Displays a title and a short subheader describing the app
st.title("Sales Summary Analysis")
st.subheader("Analyzing sales data to identify trends and insights")

# small dataset
data = {
    "Product": ["Kurtis", "Leggings", "Lakme", "Ponds", "Bata", "Redtape"],
    "Category": ["Fashion", "Fashion", "Beauty", "Beauty", "Footwear", "Accessories"],
    "Sales": [1200, 2500, 800, 450, 4500, 1100]
}
df = pd.DataFrame(data)
print(df)

st.sidebar.header("Filter Options")
categories = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select a Category:", categories)

filtered_df = df[df["Category"] == selected_category]
st.subheader(f"Sales Data for {selected_category}")
st.dataframe(filtered_df)

st.write(f"### Showing results for: {selected_category}")
st.dataframe(filtered_df, use_container_width=True)

st.write("### Sales Trend")
st.line_chart(filtered_df.set_index("Product")["Sales"])

