import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")

if option == "Page Info":
    st.sidebar.title("ABOUT THE APPLICATION")

    st.sidebar.write("""
    **AI Interview Assistant**
    
    An AI-powered web application designed to help
    students, freshers and job seekers prepare for
    technical interviews.
    """)

    st.sidebar.divider()

    st.sidebar.subheader("Purpose")
    st.sidebar.write("""
    The main purpose of this application is to make
    interview preparation easier, faster and more
    effective using Artificial Intelligence.
    """)

    st.sidebar.subheader("Key Features")
    st.sidebar.write("""
    - Generates interview questions and answers.
    - Supports multiple technical job roles.
    - Provides Beginner, Intermediate and Advanced
      difficulty levels.
    - Allows users to select 1 to 10 questions.
    - Supports multiple AI language models.
    - Provides instant AI-generated responses.
    """)

    st.sidebar.subheader("Available Job Roles")
    st.sidebar.write("""
    - Python Developer
    - ML Developer
    - Data Analyst
    - Software Engineer
    - DevOps Engineer
    - Network Engineer
    """)

    st.sidebar.subheader("Technologies Used")
    st.sidebar.write("""
    - Python – Programming Language
    - Streamlit – Web Application Framework
    - Groq API – AI Model Integration
    - LLM – Natural Language Generation
    - GitHub – Source Code Management
    """)

    st.sidebar.subheader("How It Works")
    st.sidebar.write("""
    1. Select your desired job role.
    2. Choose the difficulty level.
    3. Select an AI model.
    4. Choose the number of questions.
    5. Click Generate.
    6. Get interview questions with answers.
    """)

    st.sidebar.subheader("Benefits")
    st.sidebar.write("""
    - Improves technical interview preparation.
    - Saves time in searching interview questions.
    - Helps students practise different difficulty levels.
    - Supports self-learning.
    - Builds confidence for technical interviews.
    """)

    st.sidebar.divider()

    st.sidebar.caption("Developed by Shivani T C")
    st.sidebar.caption("Powered by Python, Streamlit and Groq")
st.title("AI Interview Assistant")
st.caption("Launched by Shivani T C")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "DevOps Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
mymodel = st.selectbox("Model", ["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"])
num_questions = st.slider("Number of Questions", 1, 10, 5)
key = st.secrets['GROQ_API_KEY']
prompt = (
    f"Give {num_questions} frequently asked interview questions "
    f"with answers for the job role {role} "
    f"with {difficulty} difficulty level."
)
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(model=mymodel, messages = [{"role":"system", "content" : "You are an expert and experienced Technical Interviewer"},{"role":"user","content":prompt}],temperature=0.3)
  st.write(response.choices[0].message.content)
st.caption("Powered By GitHub and Streamlit")
