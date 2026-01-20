import streamlit as st
from agent import ThoughtfulAgent

# Page configuration
st.set_page_config(
    page_title="Thoughtful AI Support Agent",
    page_icon="🤖",
    layout="centered"
)

# Initialize Agent
@st.cache_resource
def get_agent():
    return ThoughtfulAgent()

agent = get_agent()

# Sidebar for configuration
with st.sidebar:
    st.image("https://images.crunchbase.com/image/upload/c_pad,h_170,w_170,f_auto,b_white,q_auto:eco,dpr_1/v1684852927/y5y5y5y5y5y5y5y5y5y5") # Placeholder or Thoughtful AI logo if available
    st.title("Settings")
    api_key = st.text_input("OpenAI API Key (Optional)", type="password", help="Providing a key allows the agent to answer general questions beyond its predefined knowledge base.")
    
    if api_key:
        agent.set_api_key(api_key)
        st.success("API Key set!")
    else:
        agent.set_api_key(None)
        
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This agent accepts questions about **Thoughtful AI**'s agents (EVA, CAM, PHIL).")

# Main Interface
st.title("Thoughtful AI Support Agent")
st.markdown("ask me anything about Thoughtful AI's automation agents!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm here to help you learn about Thoughtful AI's agents. Ask me about EVA, CAM, or PHIL!"}
    ]

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("What would you like to know?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
        
    # Get response from agent
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = agent.get_response(prompt)
        message_placeholder.markdown(full_response)
        
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
