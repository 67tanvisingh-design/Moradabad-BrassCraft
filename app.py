
import streamlit as st

st.set_page_config(
    page_title="Moradabad BrassCraft",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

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
    st.title("🎨 Design Gallery")
    st.write("Our brassware design collection is coming soon.")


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
    st.title("🏺 Artisan Products")
    st.write("Your digital product catalogue is coming soon.")

elif page == "About Moradabad":
    st.title("About Moradabad")
    st.write(
        "Moradabad is widely known for its traditional "
        "brassware and metal handicraft industry."
    )
