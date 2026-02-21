import streamlit as st
from crew import restaurant_crew

# Page config
st.set_page_config(page_title="AI Restaurant Agent", page_icon="🍽️")

# Title
st.title("🍽️ AI Restaurant Booking Agent")
st.caption("Book restaurants intelligently using AI agents")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box 
user_input = st.chat_input("What would you like to do?")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Run agent
    with st.chat_message("assistant"):
        with st.spinner("🤖 Thinking..."):
            result = restaurant_crew.kickoff(
                inputs={"user_input": user_input}
            )
        st.markdown(result)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": result})