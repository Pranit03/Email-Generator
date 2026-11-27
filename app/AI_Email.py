from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

llm= ChatGroq(model ="openai/gpt-oss-20b")

prompt = ChatPromptTemplate.from_template(
    """
    Write an email based on the following details.
    
    Recpient: {recipient}
    purpose: {purpose}
    Tone: {tone}

    Generate a complete email with:
    -Subject
    -Greeting
    -Email Body
    -Closing

    """)

chain = prompt | llm

st.title("AI Email Genrator")
st.write("Genrate emails easily using AI.")


recipient = st.text_area("Enter recipient name: ")

purpose = st.text_area("What is purpose of the email ?")

tone = st.selectbox("Select Email Tone",["Formal", "Friendly", "Professionl"])


if st.button ("Generate Email"):
    if recipient.strip() and purpose.strip():
        with st.spinner("Generating email..."):
            response = chain.invoke({"recipient": recipient, "purpose": purpose, "tone": tone})
        
        st.subheader("Genrated Email:")
        st.write(response.content)

    else:
        st.warning("Please enter all Details.")
