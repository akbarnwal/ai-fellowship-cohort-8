import requests
import streamlit as st

from api_client import get_products, get_users

st.set_page_config(page_title="Fake REST API Explorer", layout="wide")
st.title("Fake REST API Explorer")
st.write("Consume users and products from an existing REST API.")
st.caption("Data source: DummyJSON | HTTP method: GET")

limit = st.selectbox("Number of records to load", [5, 10, 20, 30, 50], index=1)

if st.button("Refresh data"):
    st.rerun()

try:
    with st.spinner("Calling the fake REST API..."):
        users = get_users(limit)
        products = get_products(limit)

    st.success("Data loaded successfully.")

    user_tab, product_tab = st.tabs(["Users", "Products"])

    with user_tab:   
        st.subheader("User list")
        st.metric("Users returned", len(users))


        user_rows = [
            {
                "ID": user.get("id"),
                "First Name": user.get("firstName"),
                "Last Name": user.get("lastName"),
                "Email": user.get("email"),
                "Age": user.get("age"),
                "Gender": user.get("gender"),
                "Company": user.get("company", {}).get("name"),
                "City": user.get("address", {}).get("city"),
                "Department" : user.get("company",{}).get("department")
            }
            for user in users
        ]
        st.dataframe(user_rows, use_container_width=True, hide_index=True)

    with product_tab:
        st.subheader("Product list")
        st.metric("Products returned", len(products))

        product_rows = [
            {
                "ID": product.get("id"),
                "Title": product.get("title"),
                "Category": product.get("category"),
                "Price": product.get("price"),
                "Rating": product.get("rating"),
                "Stock": product.get("stock"),
                "Brand": product.get("brand"),
                "Rating" : product.get("reviews", {})[0].get("rating"),
                "Weight" : product.get("weight")
            }
            for product in products
        ]
        st.dataframe(product_rows, use_container_width=True, hide_index=True)

except requests.RequestException as exc:
    st.error("Could not contact the fake REST API.")
    st.code(str(exc))
    st.info("Check your internet connection and try refreshing the page.")
except (KeyError, TypeError, ValueError) as exc:
    st.error("The API response was not in the expected format.")
    st.code(str(exc))