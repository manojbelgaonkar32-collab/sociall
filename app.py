import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

st.set_page_config(page_title="Social Media AI Agent", layout="wide")

st.title("🚀 Social Media AI Agent – Pro Edition")
st.write("Generate ideas, captions, hashtags, content plans & more.")

platform = st.sidebar.selectbox(
    "Choose Platform",
    ["Instagram", "LinkedIn", "Twitter", "YouTube"]
)

topic = st.sidebar.text_input("Enter your niche/topic (e.g., fitness, travel, AI):")

tabs = st.tabs([
    "🏠 Home", "💡 Ideas", "✍ Captions", "🔖 Hashtags",
    "📅 Weekly Plan", "📆 30-Day Calendar", "🎣 Hooks",
    "👤 Bio Generator", "🖼️ Image → Caption"
])

def generate(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

with tabs[0]:
    st.header("Welcome 👋")
    st.write("Choose a tab above to generate content.")

with tabs[1]:
    st.subheader("💡 Content Ideas")
    if st.button("Generate Ideas"):
        prompt = f"Generate 10 creative {platform} content ideas on the topic: {topic}."
        st.write(generate(prompt))

with tabs[2]:
    st.subheader("✍ Caption Generator")
    caption_type = st.selectbox("Caption Style", [
        "Short caption", "Long storytelling", "Sales/CTA", "Funny caption"
    ])
    if st.button("Generate Caption"):
        prompt = f"Write a {caption_type} for {platform} about {topic}. Add emojis."
        st.write(generate(prompt))

with tabs[3]:
    st.subheader("🔖 Hashtags")
    num = st.slider("Number of hashtags", 5, 30, 15)
    if st.button("Generate Hashtags"):
        prompt = f"Generate {num} trending hashtags for {topic} on {platform}."
        st.write(generate(prompt))

with tabs[4]:
    st.subheader("📅 Weekly Content Plan")
    if st.button("Weekly Plan"):
        prompt = f"Create a 7-day {platform} content plan about {topic}."
        st.write(generate(prompt))

with tabs[5]:
    st.subheader("📆 30-Day Calendar")
    if st.button("30-Day Plan"):
        prompt = f"Generate a 30-day content calendar for {platform} about {topic}."
        st.write(generate(prompt))

with tabs[6]:
    st.subheader("🎣 Hooks")
    if st.button("Generate Hooks"):
        prompt = f"Create 15 attention-grabbing hooks for {platform} posts about {topic}."
        st.write(generate(prompt))

with tabs[7]:
    st.subheader("👤 Bio Generator")
    if st.button("Generate Bio"):
        prompt = f"Create a professional bio for {platform} for someone in {topic}."
        st.write(generate(prompt))

with tabs[8]:
    st.subheader("🖼️ Image → Caption")
    img = st.file_uploader("Upload an image", type=["png", "jpg"])
    if img and st.button("Generate Image Caption"):
        prompt = f"Generate a caption + hashtags for a {platform} post. Topic: {topic}."
        st.write(generate(prompt))
