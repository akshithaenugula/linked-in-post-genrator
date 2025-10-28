import streamlit as st
from post_templates import TEMPLATES
from utils import generate_hashtags, add_call_to_action

st.set_page_config(page_title="LinkedIn Post Generator", page_icon="💼")

st.title("💼 LinkedIn Post Generator")
st.markdown("Transform your career updates into engaging LinkedIn posts.")

# Input section
update = st.text_input("Enter your career update or achievement", placeholder="E.g., Got promoted to Senior Developer...")

post_type = st.selectbox("Select Post Type", options=list(TEMPLATES.keys()))
tone = st.selectbox("Select Tone & Style", options=list(TEMPLATES[post_type].keys()))

include_hashtags = st.checkbox("Include relevant hashtags", value=True)
include_cta = st.checkbox("Add call-to-action for engagement", value=True)

if st.button("Generate Post"):
    if not update.strip():
        st.warning("Please enter a career update to generate your post.")
    else:
        template = TEMPLATES[post_type][tone]
        post = template.format(update=update)

        if include_hashtags:
            post += "\n\n" + generate_hashtags(update)
        if include_cta:
            post += "\n\n" + add_call_to_action()

        st.subheader("📢 Post Preview")
        st.text_area("Your LinkedIn Post", value=post, height=200)
        # Inject custom CSS to style the button
st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: #1f77b4;
        color: white;
        border: none;
        padding: 0.5em 1em;
        font-weight: bold;
        border-radius: 5px;
        transition: background-color 0.3s ease;
    }
    div.stButton > button:first-child:hover {
        background-color: #135e96;
    }
    </style>
    """, unsafe_allow_html=True)