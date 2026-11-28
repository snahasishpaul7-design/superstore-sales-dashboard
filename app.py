
from sales import SalesData
import streamlit as st
import plotly.express as px

sales = SalesData("superstore_sales.csv")

st.markdown("""
<style>

.block-container {
    max-width: 1100px;
    margin: auto;
    padding-top: 2rem;
}

.main-title {
    text-align: center;
    color: green;
    font-size: 40px;
    font-weight: bold;
}

.sub-title {
    text-align: center;
    color: gray;
    font-size: 16px;
}

.metric-card {
    background-color: whitesmoke;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 15px;
}

.metric-name {
    font-size: 16px;
    color: dimgray;
}

.metric-value {
    font-size: 25px;
    font-weight: bold;
}

.st-key-download_btn button:hover {
    background-color: green;
    color: white;
    border-color: green;
}

</style>
""", unsafe_allow_html=True)


# Dashboard Title
st.markdown(
    '<div class="main-title">Sales Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Company Business Performance Overview</div>',
    unsafe_allow_html=True
)

st.divider()


# Dataset Explorer
st.subheader("📊 Dataset Explorer")

if st.toggle("Show Head"):
    rows = st.number_input(
        "How many rows do you want to see from top?",
        min_value=1,
        max_value=9995,
        key="head_rows",
    )
    st.dataframe(sales.show_head(int(rows)))


if st.toggle("Show Tail"):
    rows = st.number_input(
        "How many rows do you want to see from bottom?",
        min_value=1,
        max_value=9995,
        key="tail_rows",
    )
    st.dataframe(sales.show_tail(int(rows)))


if st.checkbox("Show info about the csv file"):
    st.text(sales.show_info())


if st.checkbox("Show the statistics of the csv"):
    st.dataframe(sales.show_statistics())


if st.checkbox("Show Columns"):
    st.write(sales.show_columns())


if st.checkbox("Show data"):
    row = st.number_input(
        "Which row data do you want to see",
        min_value=1,
        max_value=9995,
        value=1,
        step=1
    )
    st.dataframe(sales.show_rownumber(int(row)))


st.divider()


# Data Quality
st.subheader("Data Quality")

if st.checkbox("Show missing values"):
    missing = sales.show_null()
    st.dataframe(missing.to_frame(name="Missing Values"))


if st.checkbox("Show Duplicate values"):
    st.dataframe(sales.dupli_rows())
    st.metric("Duplicate Rows", sales.dupli())


st.divider()


# Sales Performance
st.subheader(" Sales Performance Overview")

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-name">Total Sales</div>
        <div class="metric-value" style="color:blue;">
            {sales.total_sales():,.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)


with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-name">Total Profit</div>
        <div class="metric-value" style="color:green;">
            {sales.total_profit():,.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)


col3, col4 = st.columns(2)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-name">Total Loss</div>
        <div class="metric-value" style="color:red;">
            {sales.total_loss():,.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)


with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-name">Total Quantity Sold</div>
        <div class="metric-value" style="color:purple;">
            {sales.total_quantity():,}
        </div>
    </div>
    """, unsafe_allow_html=True)

col5, col6 = st.columns(2)

with col5:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-name"style = "color:Green;">Average Sales</div>
            <div class="metric-value" style="color: blue;">
                {sales.avg_sale():,.2f}
            </div>
        </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-name">Average Profit</div>
            <div class="metric-value" style="color: green;">
                {sales.avg_profit():.2f}
            </div>
        </div>
    """, unsafe_allow_html=True)
    

# Category Analysis

st.subheader("Category-wise Sales & Profit Analysis")

if st.checkbox("Show Category Analysis"):

    category = sales.catagory_analysis()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Category-wise Sales</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(category[["Sales"]])

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Category-wise Profit</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(category[["Profit"]])

    #plotly
    fig = px.bar(
        category.reset_index(),
        x="Category",
        y=["Sales", "Profit"],
        barmode="group",
        title="Category-wise Sales & Profit"
    )

    st.plotly_chart(fig, use_container_width=True)


# Region Analysis

st.subheader("Region-wise Sales & Profit Analysis")

if st.checkbox("Show Region Analysis"):

    region = sales.region_analysis()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Region-wise Sales</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(region[["Sales"]])

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Region-wise Profit</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(region[["Profit"]])
    
    fig1 = px.bar(
        region.reset_index(),
        x="Region",
        y=["Sales", "Profit"],
        barmode="group",
        title="Region Wise Sales % Profit"
    )

    st.plotly_chart(fig1, use_container_width=True)
        
        


# Segment Analysis

st.subheader("Segment-wise Sales & Profit Analysis")

if st.checkbox("Show Segment Analysis"):

    segment = sales.segment_analysis()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Segment-wise Sales</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(segment[["Sales"]])

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Segment-wise Profit</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(segment[["Profit"]])
    
    fig1 = px.bar(
        segment.reset_index(),
        x="Segment",
        y=["Sales", "Profit"],
        barmode="group",
        title="Segment Wise Sales % Profit"
    )

    st.plotly_chart(fig1, use_container_width=True)


# Sub-Category Analysis

st.subheader("Sub-Category-wise Sales & Profit Analysis")

if st.checkbox("Show Sub-Category Analysis"):
    
    subcategory = sales.sub_catagory_analysis()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Sub-Category Sales</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(subcategory[["Sales"]])

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-name">Sub-Category Profit</div>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(subcategory[["Profit"]])
        
    fig = px.bar(
        subcategory.reset_index(),
        x="Sales",
        y="Sub-Category",
        orientation="h",
        title="Sub-Category-wise Sales"
    )

    st.plotly_chart(fig, use_container_width=True)



st.subheader("After Filtering The Data")

selected_region = st.selectbox(
    "Select Region",
    ["All"] + sorted(sales.df["Region"].dropna().unique().tolist())
)

selected_segment = st.selectbox(
    "Select Segment",
    ["All"] + sorted(sales.df["Segment"].dropna().unique().tolist())
)

selected_category = st.selectbox(
    "Select Category",
    ["All"] + sorted(sales.df["Category"].dropna().unique().tolist())
)
if selected_category == "All":
    sub_category = sorted(sales.df["Sub-Category"].dropna().unique().tolist())
else:
    sub_category = sorted(sales.df.loc[sales.df["Category"] == selected_category, "Sub-Category"].dropna().unique().tolist())

selected_sub_category = st.selectbox(
    "Select Sub-Category",
    ["All"] + sub_category
)
    
filtered_df = sales.filter_data(
    selected_region,
    selected_segment,
    selected_category,
    selected_sub_category
    
)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()

st.write(f"Total Sales:{total_sales:,.0f}")
st.write(f"Total Profit:{total_profit:,.0f}")
st.write("Total Quantity:", f"{total_quantity:,.0f}")


st.write("Filtered Rows:", len(filtered_df))

st.dataframe(filtered_df, use_container_width=True)

total_loss = sales.filtered_loss(filtered_df)

st.write("Total Loss:", f"{total_loss:,.0f}")

category_filtered = sales.catagory_filter(filtered_df)
region_filtered = sales.region_filter(filtered_df)
segment_filtered = sales.segment_filter(filtered_df)
sub_category_filtered = sales.sub_catagory_filter(filtered_df)

st.write("Category Filter Data Analysis")
st.dataframe(category_filtered)

st.write("Region Filter Data Analysis")
st.dataframe(region_filtered)

st.write("Segment Filter Data Analysis")
st.dataframe(segment_filtered)

st.write("Sub-Category Filter Data Analysis")
st.dataframe(sub_category_filtered)

st.write("Category Filter Data Analysis")
st.dataframe(category_filtered, use_container_width=True)





fig1 = px.bar(
    category_filtered,
    x=category_filtered.index,
    y=["Sales", "Profit"],
    barmode="group",
    title="Category Wise Sales and Profit"
)
st.plotly_chart(fig1, use_container_width=True)


# Region Analysis
st.write("Region Filter Data Analysis")
st.dataframe(region_filtered, use_container_width=True)

fig2 = px.bar(
    region_filtered,
    x=region_filtered.index,
    y=["Sales", "Profit"],
    barmode="group",
    title="Region Wise Sales and Profit"
)
st.plotly_chart(fig2, use_container_width=True)


# Segment Analysis
st.write("Segment Filter Data Analysis")
st.dataframe(segment_filtered, use_container_width=True)

fig3 = px.bar(
    segment_filtered,
    x=segment_filtered.index,
    y=["Sales", "Profit"],
    barmode="group",
    title="Segment Wise Sales and Profit"
)
st.plotly_chart(fig3, use_container_width=True)


# Sub-Category Analysis
st.write("Sub-Category Filter Data Analysis")
st.dataframe(sub_category_filtered, use_container_width=True)

fig4 = px.bar(
    sub_category_filtered,
    x=sub_category_filtered.index,
    y=["Sales", "Profit"],
    barmode="group",
    title="Sub-Category Wise Sales and Profit"
)
st.plotly_chart(fig4, use_container_width=True)

start_date = st.date_input(
    "Select Start Date",
    sales.df["Order Date"].min().date()
)
end_date = st.date_input(
    "Select End Date",
    sales.df["Order Date"].max().date()
)

date_filtered_df = filtered_df[
    (filtered_df["Order Date"].dt.date >= start_date) &
    (filtered_df["Order Date"].dt.date <= end_date)
]

st.write("Download Filtered Data")

st.write("Selected Region:", selected_region)
st.write("Selected Segment:", selected_segment)
st.write("Selected Category:", selected_category)
st.write("Selected Sub-Category:", selected_sub_category)

st.write("Selected Start Date:", start_date)
st.write("Selected End Date:", end_date)

st.write("Total Filtered Rows:", len(date_filtered_df))

csv_data = date_filtered_df.to_csv(index=False).encode("utf-8")

with st.container(key="download_btn"): #for using hover u need to use key
    st.download_button(
        label="Download Filtered Data",
        data=csv_data,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
        width="content"
    )

st.write("Selected Date Range Data")
st.dataframe(date_filtered_df, use_container_width=True)

st.write("Total Filtered Rows:", len(date_filtered_df))
st.write("Selected Date Range Data")
st.dataframe(date_filtered_df, use_container_width=True)

st.write("Total Filtered Rows:", len(date_filtered_df))


top_product = sales.top_product(date_filtered_df)

st.write("Top 5 Products Analysis")

st.dataframe(top_product, use_container_width=True)

fig = px.bar(
    top_product,
    x=top_product.values,
    y=top_product.index,
    orientation="h",
    title="Top 5 Products by Sales",
    labels={
        "x": "Total Sales",
        "y": "Product Name"
    }
)

st.plotly_chart(fig, use_container_width=True)

bottom_product = sales.bottom_product(date_filtered_df)

st.write("Bottom 5 Products Analysis")
st.dataframe(bottom_product, use_container_width=True)

fig = px.bar(
    bottom_product,
    x=bottom_product.values,
    y=bottom_product.index,
    orientation="h",
    title="Bottom 5 Products by Sales",
    labels={
        "x": "Total Sales",
        "y": "Product Name"
    }
)

st.plotly_chart(fig, use_container_width=True)


top_customer = sales.top_customers(date_filtered_df)

st.write("Top 5 Customers Analysis")
st.dataframe(top_customer, use_container_width=True)


fig = px.bar(
    top_customer,
    x=top_customer.values,
    y=top_customer.index,
    orientation="h",
    title="Top 5 Customers by Sales",
    labels={
        "x": "Total Sales",
        "y": "Customer Name"
    }
)

st.plotly_chart(fig, use_container_width=True)

monthly_data = sales.monthly_analysis(date_filtered_df)

monthly_data.index = monthly_data.index.astype(str)

fig = px.bar(
    monthly_data,
    x=monthly_data.index,
    y=["Sales", "Profit"],
    barmode="group",
    title="Monthly Sales & Profit Analysis",
    labels={
        "x": "Month",
        "value": "Amount",
        "variable": "Type"
    }
)

st.plotly_chart(fig, width="stretch")

monthly_data = sales.monthly_analysis(date_filtered_df)

monthly_data.index = monthly_data.index.astype(str)

st.write("Monthly Sales & Profit Analysis")

st.dataframe(monthly_data, use_container_width=True)
