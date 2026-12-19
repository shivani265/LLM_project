import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")

# SIDEBAR NAVIGATION
st.sidebar.title("Navigation")

option = st.sidebar.radio(
    "Select Option",
    ["Page Info", "Profile"]
)

# PAGE INFO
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
    This application makes interview preparation
    easier, faster and more effective using
    Artificial Intelligence.
    """)

    st.sidebar.subheader("Key Features")
    st.sidebar.write("""
    - Generates interview questions with answers.
    - Supports multiple technical job roles.
    - Beginner, Intermediate and Advanced levels.
    - Select 1 to 10 interview questions.
    - Supports multiple AI models.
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
    - Python
    - Streamlit
    - Groq API
    - Large Language Models (LLMs)
    - GitHub
    """)

    st.sidebar.subheader("How It Works")
    st.sidebar.write("""
    1. Select a job role.
    2. Choose difficulty level.
    3. Select an AI model.
    4. Select number of questions.
    5. Click Generate.
    6. Receive questions with answers.
    """)

    st.sidebar.subheader("Benefits")
    st.sidebar.write("""
    - Improves interview preparation.
    - Saves preparation time.
    - Enhances technical knowledge.
    - Supports self-learning.
    - Builds interview confidence.
    """)

    st.sidebar.divider()
    st.sidebar.caption("Developed by Shivani T C")
    st.sidebar.caption("Powered by Python, Streamlit and Groq")


# PROFILE
elif option == "Profile":

    st.sidebar.title("MY PROFILE")
    st.sidebar.subheader("Shivani T C")

    st.sidebar.write("AI & ML Engineering Student")

    st.sidebar.divider()

    st.sidebar.subheader("Professional Summary")
    st.sidebar.write("""
    Passionate Artificial Intelligence and Machine
    Learning student interested in developing
    innovative AI applications and solving
    real-world problems.
    """)

    st.sidebar.subheader("Education")
    st.sidebar.write("College: Sri Devi Institute of Engineering and Technology")
    st.sidebar.write("Degree: B.E.")
    st.sidebar.write("Branch: Artificial Intelligence and Machine Learning")
    st.sidebar.write("CGPA: 9.05")
    st.sidebar.write("USN: Enter Your USN")

    st.sidebar.subheader("Technical Skills")
    st.sidebar.write("""
    - Python
    - Artificial Intelligence
    - Machine Learning
    - Deep Learning
    - Data Analysis
    - Streamlit
    - GitHub
    """)

    st.sidebar.subheader("Academic Projects")
    st.sidebar.write("""
    1. AI Interview Assistant
    2. Tumakuru Groundwater Assessment
    3. Lung Cancer Detection
    """)

    st.sidebar.subheader("Career Objective")
    st.sidebar.write("""
    To build a successful career in Artificial
    Intelligence and Machine Learning by applying
    technical knowledge and developing innovative
    technology solutions.
    """)

    st.sidebar.divider()
    st.sidebar.caption("Thank you for visiting my profile!")
st.title("AI Interview Assistant")
st.caption("Launched by Shivani T C")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "DevOps Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
mymodel = st.selectbox("Model", ["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"])
num_questions = st.slider("Number of Questions", 1, 10, 1)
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
