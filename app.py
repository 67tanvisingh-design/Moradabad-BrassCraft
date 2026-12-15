
import streamlit as st
import database

st.set_page_config(
    page_title="Moradabad BrassCraft",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Initialize the database
database.create_table()
# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #F8F5EF;
}

h1, h2, h3 {
    color: #593C22;
}

p {
    color: #665747;
}

.hero {
    background: linear-gradient(120deg, #E8D4AE, #F5EBDD);
    padding: 45px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 44px;
    color: #593C22;
}

.hero p {
    font-size: 18px;
}

div.stButton > button {
    background-color: #8B642F;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
}

</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("✨ BrassCraft")
st.sidebar.caption("Moradabad Artisan Hub")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Design Gallery",
        "Cost Estimator",
        "Artisan Products",
        "Analytics Dashboard",
        "About Moradabad"
    ]
)

# Homepage
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Moradabad BrassCraft</h1>
        <p>Preserving Tradition. Empowering Artisans.</p>
        <p>Discover the beauty of Moradabad's
        extraordinary brass craftsmanship.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Welcome to the World of Brass Art")

    st.write(
        "Explore traditional craftsmanship, discover "
        "beautiful brass designs and access useful "
        "tools for artisan businesses."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("🎨 Design Gallery")
        st.write("Explore beautiful brassware designs.")

    with col2:
        st.subheader("🧮 Cost Estimator")
        st.write("Estimate production costs and prices.")

    with col3:
        st.subheader("🏺 Artisan Products")
        st.write("Organize and showcase handmade products.")

    st.divider()

    st.subheader("Our Mission")

    st.write(
        "To celebrate Moradabad's brassware heritage "
        "and explore how digital technology can create "
        "new opportunities for local artisans."
    )

# Other pages

elif page == "Design Gallery":

    st.title("🎨 Brassware Design Gallery")

    st.write(
        "Explore the beauty of Moradabad's traditional "
        "metal craftsmanship."
    )

    st.divider()

    products = [
        {
            "name": "Engraved Brass Vase",
            "category": "Decorative",
            "description": "A beautifully engraved vase featuring floral patterns.",
            "image": "https://www.dsource.in/sites/default/files/resource/brass-work-moradabad/products/minigallery/3996/20.jpg",
            "source": "https://www.dsource.in/resource/brass-work-moradabad/products"
        },
        {
            "name": "Traditional Brass Collection",
            "category": "Decorative",
            "description": "Traditional Moradabad metalware with intricate detailing.",
            "image": "https://s7ap1.scene7.com/is/image/incredibleindia/Moradabad-Metal-1-craft-hero?qlt=82&ts=1726641289877",
            "source": "https://www.incredibleindia.gov.in/en/uttar-pradesh/moradabad-metal-craft"
        },
        {
            "name": "Meena Work Vase",
            "category": "Enamel Work",
            "description": "A colourful vase featuring decorative enamel work.",
            "image": "https://giheritage.com/cdn/shop/files/colourful-green-vase-meena-work-8-inch-h.png?v=1763200166",
            "source": "https://giheritage.com/products/colourful-green-vase-meena-work-8-inch"
        },
        {
            "name": "Ornamental Brassware",
            "category": "Decorative",
            "description": "A collection of ornate brass vessels and trays.",
            "image": "https://cdn.shopify.com/s/files/1/0686/9437/6495/files/moradabad-metal-craft-make-an-image-about-this-topic_98380140-a69f-42f2-8cde-0aa0225b4f3f.png?v=1769266733",
            "source": "https://krafteria.com/blogs/news/moradabad-metal-craft"
        }
    ]

    search = st.text_input(
        "🔍 Search products",
        placeholder="Search for vases, brassware..."
    )

    categories = ["All"] + sorted(
        set(item["category"] for item in products)
    )

    selected_category = st.selectbox(
        "Filter by category",
        categories
    )

    filtered_products = [
        item for item in products
        if (
            search.lower() in item["name"].lower()
            or search.lower() in item["description"].lower()
        )
        and (
            selected_category == "All"
            or item["category"] == selected_category
        )
    ]

    st.divider()

    st.subheader(
        f"Explore Products ({len(filtered_products)})"
    )

    if filtered_products:

        columns = st.columns(2)

        for index, item in enumerate(filtered_products):

            with columns[index % 2]:

                with st.container(border=True):

                    st.image(
                        item["image"],
                        use_container_width=True
                    )

                    st.subheader(item["name"])

                    st.caption(item["category"])

                    st.write(item["description"])

                    st.markdown(
                        f"[Image / Product Source]({item['source']})"
                    )

    else:
        st.warning("No matching products found.")

    st.divider()

    st.caption(
        "Images are displayed for educational and "
        "illustrative purposes with source attribution."
    )



elif page == "Cost Estimator":

    st.title("🧮 Brassware Cost Estimator")

    st.write(
        "Calculate the estimated production cost "
        "and selling price of your brass products."
    )

    st.divider()

    st.subheader("Product Information")

    product_name = st.text_input(
        "Product Name",
        placeholder="Example: Brass Decorative Vase"
    )

    col1, col2 = st.columns(2)

    with col1:
        brass_quantity = st.number_input(
            "Brass Required (kg)",
            min_value=0.0,
            value=1.0,
            step=0.5
        )

        brass_price = st.number_input(
            "Brass Price per kg (₹)",
            min_value=0.0,
            value=1000.0,
            step=50.0
        )

        labour_cost = st.number_input(
            "Labour Cost (₹)",
            min_value=0.0,
            value=400.0,
            step=50.0
        )

    with col2:
        finishing_cost = st.number_input(
            "Finishing Cost (₹)",
            min_value=0.0,
            value=150.0,
            step=50.0
        )

        other_cost = st.number_input(
            "Other Expenses (₹)",
            min_value=0.0,
            value=100.0,
            step=50.0
        )

        markup = st.number_input(
            "Markup Percentage (%)",
            min_value=0.0,
            value=20.0,
            step=5.0
        )

    st.divider()

    if st.button("Calculate Production Cost"):

        material_cost = brass_quantity * brass_price

        total_cost = (
            material_cost
            + labour_cost
            + finishing_cost
            + other_cost
        )

        suggested_price = (
            total_cost * (1 + markup / 100)
        )

        st.success("Calculation completed!")

        st.subheader("Cost Breakdown")

        st.write(f"Product: {product_name or 'Unnamed Product'}")

        st.write(f"Material Cost: ₹{material_cost:,.2f}")
        st.write(f"Labour Cost: ₹{labour_cost:,.2f}")
        st.write(f"Finishing Cost: ₹{finishing_cost:,.2f}")
        st.write(f"Other Expenses: ₹{other_cost:,.2f}")

        st.divider()

        st.metric(
            "Total Production Cost",
            f"₹{total_cost:,.2f}"
        )

        st.metric(
            "Suggested Selling Price",
            f"₹{suggested_price:,.2f}"
        )

        st.caption(
            "Note: This is an estimate based on "
            "the values entered by the user."
        )



elif page == "Artisan Products":

    st.title("🏺 Artisan Product Manager")

    st.write(
        "Add and manage brassware products "
        "using our permanent database."
    )

    st.divider()

    st.subheader("➕ Register a New Product")

    with st.form("product_form"):

        product_name = st.text_input(
            "Product Name"
        )

        artisan_name = st.text_input(
            "Artisan Name"
        )

        category = st.selectbox(
            "Product Category",
            [
                "Decorative",
                "Kitchenware",
                "Home Decor",
                "Religious Items",
                "Lighting",
                "Other"
            ]
        )

        description = st.text_area(
            "Product Description"
        )

        price = st.number_input(
            "Selling Price (₹)",
            min_value=0.0,
            value=500.0,
            step=50.0
        )

        submitted = st.form_submit_button(
            "Save Product"
        )

        if submitted:

            if product_name.strip() and artisan_name.strip():

                database.add_product(
                    product_name,
                    artisan_name,
                    category,
                    description,
                    price
                )

                st.success(
                    "Product saved successfully!"
                )

            else:

                st.error(
                    "Please enter the product name "
                    "and artisan name."
                )

    st.divider()

    
    st.subheader("📦 Registered Products")
    import pandas as pd

    products = database.get_products()

    if products:

        backup_df = pd.DataFrame(
            products,
            columns=[
                "Product ID",
                "Product Name",
                "Artisan Name",
                "Category",
                "Description",
                "Selling Price"
            ]
        )

        csv_data = backup_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Product Backup",
            data=csv_data,
            file_name="moradabad_brasscraft_backup.csv",
            mime="text/csv"
        )
    products = database.get_products()

    if products:

        st.write(
            f"Total registered products: {len(products)}"
        )

        for product in products:

            product_id = product[0]

            with st.container(border=True):

                st.subheader(product[1])

                st.caption(
                    f"Product ID: {product_id}"
                )

                st.write(f"Artisan: {product[2]}")
                st.write(f"Category: {product[3]}")
                st.write(product[4])

                st.metric(
                    "Selling Price",
                    f"₹{product[5]:,.2f}"
                )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button(
                        "✏️ Edit Product",
                        key=f"edit_{product_id}"
                    ):
                        st.session_state["editing_product_id"] = product_id
                        st.session_state.pop("pending_delete_id", None)
                        st.rerun()

                with col2:
                    if st.button(
                        "🗑️ Delete Product",
                        key=f"delete_{product_id}"
                    ):
                        st.session_state["pending_delete_id"] = product_id
                        st.session_state.pop("editing_product_id", None)
                        st.rerun()

                # EDIT PRODUCT FORM

                if st.session_state.get("editing_product_id") == product_id:

                    st.divider()
                    st.subheader("Edit Product Details")

                    category_options = [
                        "Decorative",
                        "Kitchenware",
                        "Home Decor",
                        "Religious Items",
                        "Lighting",
                        "Other"
                    ]

                    if product[3] not in category_options:
                        category_options.append(product[3])

                    with st.form(f"edit_form_{product_id}"):

                        new_name = st.text_input(
                            "Product Name",
                            value=product[1]
                        )

                        new_artisan = st.text_input(
                            "Artisan Name",
                            value=product[2]
                        )

                        new_category = st.selectbox(
                            "Category",
                            category_options,
                            index=category_options.index(product[3])
                        )

                        new_description = st.text_area(
                            "Description",
                            value=product[4] or ""
                        )

                        new_price = st.number_input(
                            "Selling Price (₹)",
                            min_value=0.0,
                            value=float(product[5]),
                            step=50.0
                        )

                        save_changes = st.form_submit_button(
                            "Save Changes"
                        )

                        if save_changes:

                            if new_name.strip() and new_artisan.strip():

                                database.update_product(
                                    product_id,
                                    new_name,
                                    new_artisan,
                                    new_category,
                                    new_description,
                                    new_price
                                )

                                st.session_state.pop(
                                    "editing_product_id", None
                                )

                                st.success(
                                    "Product updated successfully!"
                                )

                                st.rerun()

                            else:
                                st.error(
                                    "Product name and artisan name are required."
                                )

                # DELETE CONFIRMATION

                if st.session_state.get("pending_delete_id") == product_id:

                    st.warning(
                        "Are you sure you want to delete this product?"
                    )

                    confirm_col, cancel_col = st.columns(2)

                    with confirm_col:
                        if st.button(
                            "Yes, Delete",
                            key=f"confirm_delete_{product_id}"
                        ):

                            database.delete_product(product_id)

                            st.session_state.pop(
                                "pending_delete_id", None
                            )

                            st.success(
                                "Product deleted successfully!"
                            )

                            st.rerun()

                    with cancel_col:
                        if st.button(
                            "Cancel",
                            key=f"cancel_delete_{product_id}"
                        ):

                            st.session_state.pop(
                                "pending_delete_id", None
                            )

                            st.rerun()

    else:

        st.info(
            "No products registered yet."
        )





    
elif page == "Analytics Dashboard":

    import pandas as pd

    st.title("📊 Artisan Analytics Dashboard")

    st.write(
        "Explore product statistics and pricing "
        "using saved artisan data."
    )

    st.divider()

    products = database.get_products()

    if products:

        df = pd.DataFrame(
            products,
            columns=[
                "ID",
                "Product Name",
                "Artisan Name",
                "Category",
                "Description",
                "Price"
            ]
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Products",
            len(df)
        )

        col2.metric(
            "Categories",
            df["Category"].nunique()
        )

        col3.metric(
            "Average Price",
            f"₹{df['Price'].mean():,.2f}"
        )

        st.divider()

        st.subheader("Products by Category")

        st.bar_chart(
            df["Category"].value_counts()
        )

        st.divider()

        st.subheader("Product Price Comparison")

        st.bar_chart(
            df.set_index("Product Name")["Price"]
        )

        st.divider()

        st.subheader("Complete Product Records")

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.info(
            "No products found in the database."
        )


elif page == "About Moradabad":
    st.title("About Moradabad")
    st.write(
        "Moradabad is widely known for its traditional "
        "brassware and metal handicraft industry."
    )
