# 🌍 Azure AI Travel Assistant

![Azure](https://img.shields.io/badge/azure-%230072C6.svg?style=for-the-badge&logo=microsoftazure&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991.svg?style=for-the-badge&logo=OpenAI&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

An intelligent, conversational travel agent built with **Streamlit** and powered by **Azure OpenAI**. This application serves as a dynamic travel assistant for Margie's Travel, answering user queries by utilizing advanced natural language processing. 

What makes this assistant special is its ability to use **Tools**! By leveraging dynamic capability routing, the assistant can intelligently decide whether to query the web for real-time information or search internal documents via a Vector Store.

---

## ✨ Features

- **Modern Chat UI**: A sleek, dark-themed Streamlit interface built for seamless conversational experiences.
- **Persistent Chat History**: Session state caching allows you to retain your conversation history throughout your session.
- **Dynamic File Search (RAG)**: Automatically uploads travel brochures (PDFs) to an Azure OpenAI Vector Store. The AI securely searches these internal documents to answer specific questions about Margie's Travel services.
- **Live Web Search capability**: Enables the AI model to browse the web for general destinations, events, or current travel advice.
- **Sidebar Configurations**: Easily toggle the AI's access to the Web Search or File Search tools directly from the UI.
- **Stateless/Stateful resets**: Start a new chat or gracefully quit the app with quick sidebar actions.

## 🚀 Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **AI / LLM**: [Azure OpenAI Service](https://azure.microsoft.com/en-us/products/ai-services/openai-service)
- **SDK**: `openai` (Official Python SDK)
- **Authentication**: `azure-identity` (DefaultAzureCredential)
- **Environment Management**: `python-dotenv`

---

## 📋 Prerequisites

To run this project locally, you need the following:
1. **Python 3.8+** installed on your machine.
2. **Azure Subscription** with an active Azure OpenAI resource.
3. Your Azure account must have sufficient permissions to run models and manage vector stores.
4. **Azure CLI** installed for authentication.

---

## 🛠️ Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Hassan-asim/azure-ai-travel-assistant.git
cd azure-ai-travel-assistant/labfiles/tools/python/tools-app
```

### 2. Install Dependencies
It's recommended to use a virtual environment. Install the required Python packages:
```bash
pip install -r requirements.txt
pip install streamlit
```

### 3. Setup Environment Variables
Create a `.env` file in the `tools-app` directory and add your Azure OpenAI configurations:
```env
AZURE_OPENAI_ENDPOINT="https://<YOUR_RESOURCE_NAME>.openai.azure.com/openai/v1"
MODEL_DEPLOYMENT="<YOUR_DEPLOYMENT_NAME>"
```

### 4. Authenticate to Azure
Use the Azure CLI to log in to your account. This uses `DefaultAzureCredential` to secure token-based access without needing to hardcode API keys in your environment.
```bash
az login
```
*(Follow the prompt in your browser to sign in).*

---

## 🏃‍♂️ Running the Application

Once authenticated, start the Streamlit server:

```bash
python -m streamlit run streamlit_app.py
```

The application will launch in your default web browser (typically at `http://localhost:8501`).

### Example Queries to Try:
- *"What's happening in San Francisco next month?"* (The AI will trigger the **Web Search** tool)
- *"What hotels does Margie's Travel offer there?"* (The AI will trigger the **File Search** tool against the provided brochures)

---

## 📂 Key Project Structure

```text
├── labfiles/tools/python/tools-app/
│   ├── streamlit_app.py      # Main Streamlit frontend application
│   ├── tools-app.py          # Original CLI version of the app
│   ├── brochures/            # Directory containing PDF files for Vector Store upload
│   ├── requirements.txt      # Python dependencies
│   └── .env                  # Environment configurations (not tracked by Git)
└── README.md                 # Project documentation
```

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/Hassan-asim/azure-ai-travel-assistant/issues).

## 📝 Acknowledgments
Based on Microsoft Learn's "Develop Generative AI Solutions in Azure" exercise paths, completely modernized and expanded with a Streamlit UI and advanced tooling integrations.
