import openai

def generate_linkedin_content(profile_bio, industry, goals, post_type="Text Post"):
    prompt = f"""
    You are a professional LinkedIn content creator.
    Generate a {post_type.lower()} for someone in the {industry} industry.
    Bio: {profile_bio}
    Branding Goal: {goals}
    Include a strong hook, value-rich body, and clear CTA.
    Keep it professional, engaging, and tailored to LinkedIn audiences.
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating content: {e}"
