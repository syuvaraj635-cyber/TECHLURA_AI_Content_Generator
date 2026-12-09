import streamlit as st

st.set_page_config(
    page_title="AI Content Generator",
    page_icon="🤖"
)

st.title("🤖 AI Content Generator")
st.write("Create content easily!")

topic = st.text_input("Enter your topic")

content_type = st.selectbox(
    "Select Content Type",
    ["Instagram Post", "Blog", "Email", "LinkedIn Post"]
)

if st.button("Generate Content"):
    if topic:
        st.subheader("Your Content")
        st.write(
            f"Here is your {content_type} about {topic}."
        )
    else:
        st.warning("Please enter a topic.")
