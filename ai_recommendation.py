from groq import Groq

client = Groq(api_key="gsk_abc123xyz")

def get_recommendation(gender):

    prompt = f"""
    Suggest fashion outfit for {gender}.
    Include:
    - Outfit
    - Colors
    - Accessories
    - Hairstyle
    """

    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content