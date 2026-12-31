import streamlit as st
import pandas as pd




st.markdown("""
<style>
.stApp {
    background-color: #FFF3E0;
}


/* Sidebar Background */
[data-testid="stSidebar"] {
    background-color: #FFE0B2;
}


/* Main Heading */
h1 {W
    color: #E65100;
}
</style>
""", unsafe_allow_html=True)


# Title
st.markdown("""
    <h1 style="
        font-family: 'Georgia';
        font-size: 50px;
        color: #FF4B4B;
        text-align: center;
        font-weight: bold;">
        🍔 FoodZo
    </h1>
""", unsafe_allow_html=True)


st.sidebar.title("Foodzo")
st.sidebar.subheader("🍽️ Your Smart Food Ordering & Analytics Platform")
st.subheader("🍽️ Your Smart Food Ordering & Analytics Platform")


col1, col2, col3 = st.columns(3)
with col2:
    st.image("pizza.png", width=350)


st.subheader("Food Order Analytics Dashboard")


# Read CSV
df = pd.read_csv("dataset.csv")


st.sidebar.header("🔍 Customer Search")
name = st.sidebar.text_input("Enter Customer Name")
if st.sidebar.button("Search"):
    result = df[df["Customer_Name"] == name]
    st.write(result)




# Display
if st.sidebar.button("📊 Dataset"):
    st.write(df)


# Missing values
if st.sidebar.button("🔍 Missing Values"):
    st.header("Missing Values")
    missing_values = df.isnull().sum()
    st.write(missing_values)


# Total Missing
if st.sidebar.button("📈 Total Missing Values"):
    st.header("Total Missing Values")
    total_missing_values = df.isnull().sum().sum()
    st.write(total_missing_values)


# Display records with missing ratings
if st.sidebar.button("📋 Missing Records"):
    st.header("Missing Records")
    missing_records = df[df["Rating"].isnull()]
    st.write(missing_records)


# Filling the values
if st.sidebar.button("🔧 Filling the Values"):
    st.header("Filling Records")
    df["Rating"] = df["Rating"].fillna(0)
    st.write(df)


# City-wise Orders Bar Chart
if st.sidebar.button("🔧 City Wise Order"):
    st.header("📊 City-wise Orders")
    city_orders = df["City"].value_counts()
    st.bar_chart(city_orders)








# Remove Duplicate Records Button
if st.sidebar.button("Remove Duplicate Records"):
    st.header("🧹 Duplicate Records Analysis")
    duplicate_count = df.duplicated().sum()


    st.write("Total Duplicate Records:", duplicate_count)
    df_cleaned = df.drop_duplicates()


    st.success("Duplicate Records Removed Successfully!")
    st.subheader("Cleaned Dataset")
    st.write(df_cleaned)




# KPI CARDS


st.header("📊 Foodzo Business Overview")


# Calculate values
total_orders = df["Order_ID"].nunique()


total_revenue = df["Total_Amount"].sum()


average_order_amount = total_revenue / total_orders if total_orders > 0 else 0


completed_orders = df[df["Order_Status"] == "Delivered"]["Order_ID"].nunique()


# Create 4 columns
col1, col2, col3, col4 = st.columns(4)


# Display KPI Cards
with col1:
    st.metric("🛒 Total Orders", total_orders,border=True)


with col2:
    st.metric("💰 Total Revenue", f"₹{total_revenue:,.2f}",border=True)


with col3:
    st.metric("📈 Average Order Amount", f"₹{average_order_amount:,.2f}",border=True)


with col4:
    st.metric("✅ Completed Orders", completed_orders,border=True)




    st.sidebar.header("Filter Orders")


city = st.sidebar.selectbox(
    "Select City",
    ["All Cities"] + list(df["City"].unique())
)


if city == "All Cities":
    filtered_df = df
else:
    filtered_df = df[df["City"] == city]


st.subheader("Filtered Order Details")
st.write(filtered_df)


# FOOD MENU SECTION

st.header("🍔 FoodZo - Our Food Menu")
st.write("Choose your favourite food and order now!")

# Food details
food_items = [
    {
        "name": "Cheese Pizza",
        "price": 299,
        "image": "pizza.png"
    },
    {
        "name": "Veg Burger",
        "price": 149,
        "image": "burger.png"
    },
    {
        "name": "French Fries",
        "price": 99,
        "image": "fries.png"
    },
    {
        "name": "Pasta",
        "price": 199,
        "image": "pasta.png"
    },
    {
        "name": "Sandwich",
        "price": 129,
        "image": "sandwich.png"
    }
]

# Create 5 columns
cols = st.columns(5)

# Display food items
for i, food in enumerate(food_items):

    with cols[i]:

        st.image(food["image"], width=150)

        st.subheader(food["name"])

        st.write(f"Price: ₹{food['price']}")

        if st.button("🛒 Order Now", key=f"order_{i}"):

            st.success(
                f"You selected {food['name']}!"
            )



# SURPRISE ME FEATURE

import random

st.header("🎲 Feeling Hungry?")

st.write("Not sure what to eat? Let FoodZo surprise you!")

# Surprise Me Button
if st.button("🎲 Surprise Me"):

    # Select random food
    surprise_food = random.choice(food_items)

    st.success("🎉 Today's Surprise Recommendation!")

    # Display food picture
    st.image(surprise_food["image"], width=250)

    # Display food name and price
    st.subheader(surprise_food["name"])

    st.write(f"💰 Price: ₹{surprise_food['price']}")

    st.balloons()

    # Order Button
    if st.button("🛒 Order This Food"):
        st.success(
            f"You selected {surprise_food['name']}!"
        )




# SPIN AND WIN FEATURE

import random

st.header("🎡 Spin & Win")
st.write("Spin the wheel and win exciting discounts!")

# Spin Button
if st.button("🎡 SPIN NOW"):

    # Random discount
    discount = random.choice([5, 10, 15, 20, 25, 30])

    st.balloons()

    st.success("🎉 Congratulations! You Won!")

    st.header(f"🎁 {discount}% OFF")

    st.write("Enjoy your discount on your next order!")




# LOSS REVENUE BUTTON

if st.sidebar.button("📉 Loss Revenue"):

    st.header("📉 Loss Revenue Analysis")

    # Find cancelled orders
    cancelled_orders = df[
        df["Order_Status"] == "Cancelled"
    ]

    # Count cancelled orders
    total_cancelled = cancelled_orders["Order_ID"].nunique()

    # Calculate loss revenue
    loss_revenue = cancelled_orders["Total_Amount"].sum()

    # Display results
    st.metric("❌ Total Cancelled Orders", total_cancelled)

    st.metric(
        "💸 Total Loss Revenue",
        f"₹{loss_revenue:,.2f}"
    )

    st.subheader("Cancelled Orders Details")

    st.write(cancelled_orders)

