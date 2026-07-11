import streamlit as st

st.set_page_config(
    page_title="Cookie Review",
    page_icon="🍪"
)

st.title("🍪 Cookie Review")
st.subheader("Shining Bakery")

customer = st.text_input("Customer", "Rachel")
baker = st.text_input("Baker", "Shining")
cookie = st.text_input("Cookie Flavor", "Marshmallow Cookies")

price = st.number_input("Price (Rp)", value=10000)
rating = st.slider("Rating", 0.0, 10.0, 8.5)

if st.button("Generate Review 🍪"):

    st.markdown("## 🧾 Cookie Review Receipt")

    st.write(f"**Customer:** {customer}")
    st.write(f"**Baker:** {baker}")
    st.write(f"**Cookie:** {cookie}")
    st.write(f"**Price:** Rp {price:,}")
    st.write(f"**Rating:** {rating}/10")

    if rating >= 9:
        st.success("⭐⭐⭐⭐⭐ Excellent Cookie")
        st.balloons()

    elif rating >= 7:
        st.success("⭐⭐⭐⭐ Good Cookie")

    elif rating >= 4:
        st.warning("⭐⭐⭐ Average Cookie")

    else:
        st.error("⭐ Needs Improvement")

    st.write("Thank you for your great cookie! 🍪")