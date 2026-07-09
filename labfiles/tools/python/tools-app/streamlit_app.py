import os
import glob
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

# Configuration and Initialization
load_dotenv()
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("MODEL_DEPLOYMENT")

# Page Config
st.set_page_config(
    page_title="Travel Assistant AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern UI
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
        font-family: 'Inter', sans-serif;
    }
    .css-1d391kg {
        background-color: #1A1C23;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background-color: #3b82f6;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        transition: background-color 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #2563eb;
    }
    .chat-container {
        padding: 2rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def init_openai_client():
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), "https://ai.azure.com/.default"
    )
    return OpenAI(
        base_url=AZURE_OPENAI_ENDPOINT,
        api_key=token_provider
    )

@st.cache_resource
def init_vector_store(_client):
    vector_store = _client.vector_stores.create(
        name="travel-brochures-st"
    )
    file_streams = [open(f, "rb") for f in glob.glob("brochures/*.pdf")]
    
    if file_streams:
        file_batch = _client.vector_stores.file_batches.upload_and_poll(
            vector_store_id=vector_store.id,
            files=file_streams
        )
        for f in file_streams:
            f.close()
            
    return vector_store.id

# App State Management
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'last_response_id' not in st.session_state:
    st.session_state.last_response_id = None

# Initialize clients
try:
    client = init_openai_client()
    vector_store_id = init_vector_store(client)
except Exception as e:
    st.error(f"Failed to initialize Azure OpenAI: {e}")
    st.stop()

# Sidebar
with st.sidebar:
    st.title("Settings")
    
    if st.button("New Chat"):
        st.session_state.messages = []
        st.session_state.last_response_id = None
        st.rerun()
        
    if st.button("Quit App"):
        st.stop()
        
    st.markdown("---")
    st.subheader("Tools Configuration")
    use_web_search = st.toggle("Enable Web Search", value=True)
    use_file_search = st.toggle("Enable File Search", value=True)

# Main Chat Interface
st.title("Travel Assistant AI")
st.markdown("Ask me about travel destinations or services offered by Margie's Travel!")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle Input
if prompt := st.chat_input("Enter a question..."):
    # Add user message to state and display
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare Tools
    tools = []
    if use_file_search and vector_store_id:
        tools.append({
            "type": "file_search",
            "vector_store_ids": [vector_store_id]
        })
    if use_web_search:
        tools.append({"type": "web_search"})

    # Fetch AI Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.responses.create(
                    model=MODEL_DEPLOYMENT,
                    instructions="""
                    You are a travel assistant that provides information on travel services available from Margie's Travel.
                    Answer questions about services offered by Margie's Travel using the provided travel brochures.
                    Search the web for general information about destinations or current travel advice.
                    """,
                    input=prompt,
                    previous_response_id=st.session_state.last_response_id,
                    tools=tools if tools else None
                )
                st.markdown(response.output_text)
                st.session_state.last_response_id = response.id
                st.session_state.messages.append({"role": "assistant", "content": response.output_text})
            except Exception as e:
                st.error(f"Error generating response: {e}")
