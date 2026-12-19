import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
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
