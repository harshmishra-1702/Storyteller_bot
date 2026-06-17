import os
import asyncio
import urllib.parse
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
import edge_tts

st.set_page_config(page_title="AI Storyteller Studio", layout="centered")

st.title("🎭 AI Storyteller Studio")
st.caption("Generate mature, thematic narratives accompanied by neural synthesized audio and custom artwork.")

load_dotenv()
client = Groq()

model_id = "llama-3.3-70b-versatile"
params = {
    "temperature": 0.7,            
    "max_completion_tokens": 1000,   
}

with st.form("story_form"):
    topic_input = st.text_input("What is the core topic of the story?", placeholder="e.g., A lone lighthouse keeper during an eclipse")
    theme_input = st.text_input("What is the mood or theme?", placeholder="e.g., Melancholic, cozy realism, dark suspense")
    
    submit_button = st.form_submit_button("Bring Story to Life ✨")

if submit_button:
    if not topic_input or not theme_input:
        st.warning("Please provide both a topic and a theme to proceed!")
    else:
        with st.spinner("Weaving your narrative and generating audio/artwork..."):
            
            prompt = f"""Write an engaging, compelling, and mature story about the following topic.
            
            Topic: {topic_input}
            Theme/Tone: {theme_input}
            
            Guidelines:
            - Avoid childish language, simplistic plot devices, or overly clichéd endings.
            - Ground the narrative in strong imagery, mature pacing, and thoughtful character actions or descriptions.
            - Keep the length concise, structured across a few beautifully crafted paragraphs."""
            
            response = client.chat.completions.create(
                model=model_id,
                messages=[{"role": "user", "content": prompt}],
                temperature=params["temperature"],
                max_completion_tokens=params["max_completion_tokens"]
            )
            story_text = response.choices[0].message.content
            
            audio_filename = "story.mp3"
            communicate = edge_tts.Communicate(story_text, "en-US-ChristopherNeural")
            asyncio.run(communicate.save(audio_filename))
            
            encoded_topic = urllib.parse.quote(topic_input)
            image_url = f"https://image.pollinations.ai/p/{encoded_topic}?width=800&height=500&seed=42"
            
            st.success("Generation Complete!")
            
            st.image(image_url, caption=f"AI Generated Artwork for: '{topic_input}'", use_container_width=True)
            
            st.write("### 🎧 Listen to the Story")
            st.audio(audio_filename, format="audio/mp3")
            
            st.write("### 📖 Read the Story")
            st.write(story_text)