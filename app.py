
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
    st.title("🧮 Cost Estimator")
    st.write("A production cost calculator is coming soon.")

elif page == "Artisan Products":
    st.title("🏺 Artisan Products")
    st.write("Your digital product catalogue is coming soon.")

elif page == "About Moradabad":
    st.title("About Moradabad")
    st.write(
        "Moradabad is widely known for its traditional "
        "brassware and metal handicraft industry."
    )
