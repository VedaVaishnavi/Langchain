# Setting Up Azure OpenAI with Your Gen AI Agent

## 📋 **What You Need**

Before setting up the `.env` file, you'll need the following information from your Azure OpenAI resource:

### 1. **Azure OpenAI Resource Info**
- **Endpoint URL** (e.g., `https://your-resource-name.openai.azure.com/`)
- **API Key** (from Keys and Endpoint section in Azure portal)
- **Deployment Name** for your chat model (e.g., `gpt-35-turbo` or `gpt-4`)
- **Embeddings Deployment Name** (e.g., `text-embedding-ada-002`)

## 🔧 **Setting Up Your .env File**

1. **Edit your `.env` file** and replace the placeholder values:

```bash
# Required for Azure OpenAI
AZURE_OPENAI_API_KEY=your-actual-api-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_VERSION=2023-12-01-preview
AZURE_OPENAI_DEPLOYMENT_NAME=your-chat-deployment-name
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=your-embeddings-deployment-name
```

### 🎯 **Example with Real Values:**
```bash
AZURE_OPENAI_API_KEY=abc123def456789...
AZURE_OPENAI_ENDPOINT=https://mycompany-openai.openai.azure.com/
AZURE_OPENAI_API_VERSION=2023-12-01-preview
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-35-turbo-chat
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=text-embedding-ada-002
```

## 🚀 **Running the Agent**

After setting up your `.env` file:

```bash
# Install dependencies (first time only)
pip install -r requirements.txt

# Run the agent
python datapipelie.py
```

## ✨ **Features:**

- **Automatic Detection**: The agent automatically detects Azure OpenAI configuration
- **Fallback Support**: Falls back to regular OpenAI if Azure config is missing
- **Secure**: API keys stored in `.env` file (not in code)
- **Error Handling**: Clear error messages if configuration is incomplete

## 🔍 **Troubleshooting:**

### If you see "Missing Azure OpenAI configuration":
1. Check that your `.env` file is in the same directory as `datapipelie.py`
2. Verify all required variables are set (no empty values)
3. Ensure your deployment names match exactly what's in Azure portal

### If you see "Deployment not found":
1. Check your deployment name in Azure OpenAI Studio
2. Ensure the deployment is in "Succeeded" state
3. Verify the API version is compatible

## 📚 **Where to Find Your Azure OpenAI Info:**

1. **Azure Portal** → Your OpenAI Resource → **Keys and Endpoint**
2. **Azure OpenAI Studio** → **Deployments** → Your model deployments