import pandas as pd
from sqlalchemy import create_engine

USER = "postgres"
PASSWORD = "post1234"   
HOST = "localhost"
PORT = "5432"
DB = "DHW"

engine = create_engine(
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}"
)

DATA_PATH = r"C:\Users\Mohamed\OneDrive\Desktop\Etl Project\Cleaned data\\"

brands = pd.read_excel(DATA_PATH + "brands.xlsx")
categories = pd.read_excel(DATA_PATH + "categories.xlsx")
customers = pd.read_excel(DATA_PATH + "customers.xlsx")
products = pd.read_excel(DATA_PATH + "products.xlsx")
orders = pd.read_excel(DATA_PATH + "orders.xlsx")
order_items = pd.read_excel(DATA_PATH + "order_items.xlsx")
staffs = pd.read_excel(DATA_PATH + "staffs.xlsx")
stores = pd.read_excel(DATA_PATH + "stores.xlsx")


# ============ DIMENSIONS ============

# Products
dim_products = products.merge(brands, on="brand_id") \
                        .merge(categories, on="category_id")

dim_products = dim_products[[
    "product_id",
    "product_name",
    "brand_name",
    "category_name",
    "list_price"
 ]]

# Customers
dim_customers = customers[[
    "customer_id",
    "first_name",
    "last_name",
    "city",
    "state"
]]

# Stores
dim_stores = stores[[
    "store_id",
    "store_name",
    "city",
    "state"
]]

# Staffs
dim_staffs = staffs[[
    "staff_id",
    "first_name",
    "last_name",
    "store_id"
]]

# Dates
dim_date = pd.DataFrame({
    "date": pd.to_datetime(orders["order_date"].unique())
})

dim_date["year"] = dim_date["date"].dt.year
dim_date["month"] = dim_date["date"].dt.month
dim_date["month_name"] = dim_date["date"].dt.month_name()
dim_date["quarter"] = dim_date["date"].dt.quarter
dim_date["day"] = dim_date["date"].dt.day
dim_date["day_name"] = dim_date["date"].dt.day_name()



# ============ FACT ============

fact_sales = (
    order_items
    .merge(orders, on="order_id", how="left")
    .merge(customers, on="customer_id", how="left")
    .merge(staffs, on="staff_id", how="left", suffixes=("", "_staff"))
    .merge(stores, on="store_id", how="left", suffixes=("", "_store"))
)

fact_sales["total_amount"] = (
    fact_sales["quantity"] * fact_sales["list_price"]
)

fact_sales = fact_sales[[
    "order_id",
    "product_id",
    "customer_id",
    "store_id",
    "staff_id",
    "order_date",
    "quantity",
    "list_price",
    "total_amount"
]]

fact_sales.rename(
    columns={"order_date": "date"},
    inplace=True
)

# ============ LOAD TO POSTGRES ============

dim_products.to_sql("dim_products", engine, if_exists="replace", index=False)
dim_customers.to_sql("dim_customers", engine, if_exists="replace", index=False)
dim_stores.to_sql("dim_stores", engine, if_exists="replace", index=False)
dim_staffs.to_sql("dim_staffs", engine, if_exists="replace", index=False)
dim_date.to_sql("dim_date", engine, if_exists="replace", index=False)

fact_sales.to_sql("fact_sales", engine, if_exists="replace", index=False)


print("Star Schema Loaded Successfully ")
