import streamlit as st
import json
from datetime import datetime
from openai import OpenAI
from scheduler import save_scheduled_post, load_scheduled_posts
from analytics import get_mock_analytics

import json

with open("config.json") as f:
    key = json.load(f)["OPENAI_API_KEY"]

client = OpenAI(api_key=key)

# --- OpenAI Configuration ---
import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --- Page Setup ---
st.set_page_config(page_title="LinkedIn Branding AI", layout="wide")
st.title("🤖 LinkedIn Personal Branding AI Agent")

# --- User Profile Input ---
st.header("👤 User Profile Input")
profile_bio = st.text_area("Paste your LinkedIn bio or describe your background", height=150)
industry = st.selectbox("Select your industry", ["AI", "Marketing", "Finance", "Healthcare", "Education"])
goals = st.text_input("What are your personal branding goals?", "Become a thought leader in AI")

# --- Industry Trends (Mock) ---
st.header("📈 Industry Trends")
trends = {
    "AI": ["LLM Agents", "AI Safety", "Multi-modal Models"],
    "Marketing": ["UGC Boom", "AI Copywriting", "Community Marketing"],
    "Finance": ["DeFi Regulation", "Robo-Advisors", "Green Investing"],
    "Healthcare": ["AI Diagnostics", "Telehealth", "Personalized Medicine"],
    "Education": ["AI Tutors", "Hybrid Learning", "Credentialing Platforms"]
}
st.write("**Latest Trends:**")
for t in trends[industry][:3]:
    st.write(f"- {t}")

# --- Content Generator ---
st.header("✍️ AI Content Generator")
post_type = st.selectbox("Select post type", ["Text Post", "Carousel Headings", "Article Intro"])

if st.button("Generate Post"):
    with st.spinner("Generating using GPT-4..."):
        prompt = f"""
        You are a LinkedIn content expert. Generate a {post_type.lower()} for someone in the {industry} industry.
        Their goal: {goals}
        Bio: {profile_bio}
        Include a hook, body, and CTA. Keep it engaging, professional, and concise.
        """

        try:
            response = client.chat.completions.create(
               model="gpt-3.5-turbo", 
               messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=500
            )
            output = response.choices[0].message.content
        except Exception as e:
            output = f"Error generating content: {e}"

        st.text_area("Generated Content", value=output, height=300)

# --- Content Scheduler ---
st.header("🗓️ Schedule Post")
post_text = st.text_area("Paste content to schedule", height=100)
schedule_date = st.date_input("Pick a date", datetime.today())
schedule_time = st.time_input("Pick a time", datetime.now().time())

if st.button("Schedule Post"):
    schedule_entry = {
        "content": post_text,
        "datetime": f"{schedule_date} {schedule_time}"
    }
    try:
        with open("static/sample_posts.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(schedule_entry)

    with open("static/sample_posts.json", "w") as f:
        json.dump(data, f, indent=2)

    st.success("✅ Post scheduled!")

# --- Analytics Section ---
st.header("📊 Engagement Analytics")
st.write("Showing mock analytics for your last 3 posts:")
analytics = [
    {"likes": 102, "comments": 18, "shares": 9, "sentiment": "Positive"},
    {"likes": 76, "comments": 10, "shares": 3, "sentiment": "Neutral"},
    {"likes": 143, "comments": 22, "shares": 14, "sentiment": "Positive"},
]

for i, post in enumerate(analytics):
    st.markdown(f"**Post {i+1}:**")
    st.write(post)
