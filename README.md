# 🤖 Risk Management Gen AI Agent

> **Intelligent risk analysis powered by LangChain and OpenAI/Azure OpenAI**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-🦜-green.svg)](https://langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange.svg)](https://openai.com/)

## 🌟 Overview

This Gen AI agent transforms risk management data analysis through natural language processing. Built with LangChain and OpenAI/Azure OpenAI, it provides intelligent insights into your risk management CSV data.

### ✨ Key Features

🔍 **Natural Language Queries** - Ask questions about your risk data in plain English  
📊 **Semantic Search** - Vector-based search across risk descriptions  
📈 **Statistical Analysis** - Generate comprehensive reports and summaries  
🎯 **Smart Filtering** - Find risks by status, level, country, and more  
💬 **Conversational Interface** - Interactive chat experience with memory  
⚡ **Fast Mode** - Quick startup without vector embeddings  

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key OR Azure OpenAI access

## 📦 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/risk-management-ai-agent.git
cd risk-management-ai-agent
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

#### Option A: OpenAI (Recommended for testing)
Create a `.env` file:
```env
OPENAI_API_KEY=sk-your-openai-api-key-here
```

#### Option B: Azure OpenAI (Recommended for production)
Create a `.env` file with Azure OpenAI credentials:
```env
AZURE_OPENAI_API_KEY=your-azure-api-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=your-chat-deployment-name
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=text-embedding-ada-002
```

> 📖 **Need help with Azure setup?** Check [AZURE_SETUP.md](AZURE_SETUP.md) for detailed instructions.

### 5. Run the Agent

#### Standard Version (with vector search)
```bash
python datapipelie.py
```

#### Fast Version (quick startup)
```bash
python datapipelie_fast.py
```

## Features

### 1. **Automatic Data Processing**
- Loads your CSV data automatically  
- Creates vector embeddings for semantic search
- Processes all risk fields for analysis

### 2. **Natural Language Queries**
Ask questions like:
- "What are the highest risk items?"
- "Show me all materialized risks"
- "Find risks related to financial issues"
- "Give me statistics about Swedish risks"
- "What actions are planned for high-risk items?"

### 3. **Built-in Tools**
- **Risk Analyzer**: Search, filter, and analyze risks
- **CSV Query Tool**: Direct data operations
- **Semantic Search**: Vector-based search across descriptions
- **Memory**: Remembers conversation context

### 4. **Summary Reports**
Generates comprehensive reports with:
- Key statistics
- Risk status distributions  
- High-risk items
- Country-wise breakdowns

## 💡 Usage Examples

### Interactive Chat
```
🔍 Ask me about risks: What are the highest risk items?

🤖 Agent: Based on the risk data, here are the top 3 highest risk items:

1. **Risk ID 174**: Summary of missing staff costs (Risk Level: 25.0)
2. **Risk ID 175**: Surveyors inc equipment for 7yrs (Risk Level: 25.0) 
3. **Risk ID 177**: Wrong labour costs (Risk Level: 25.0)

All these risks have a high impact on project costs and should be prioritized for mitigation.
```

### Programmatic Usage
```python
from datapipelie import RiskManagementAgent

# Initialize the agent
agent = RiskManagementAgent('risk_data.csv')

# Query your data
result = agent.query("Show me all completed risks")
print(result)
```

### Sample Questions You Can Ask

- *"What are the top 5 highest risk items?"*
- *"Show me all materialized risks"*
- *"Find financial-related risks"* 
- *"Give me statistics about risks by country"*
- *"Which actions are completed?"*
- *"What's the distribution of risk levels?"*

## 📁 Project Structure

```
risk-management-ai-agent/
├── 📄 datapipelie.py           # Main agent (with vector search)
├── ⚡ datapipelie_fast.py      # Fast version (quick startup)
├── 📝 example_usage.py        # Usage examples
├── 📊 risk_management_summary.csv  # Sample data
├── 📋 requirements.txt        # Dependencies
├── 🔧 .env.example           # Environment template
├── 📖 README.md              # This file
├── 🛠️ AZURE_SETUP.md         # Azure OpenAI setup guide
└── 🚫 .gitignore             # Git ignore rules
```

## 🛠️ Advanced Configuration

### Custom CSV Data
Replace `risk_management_summary.csv` with your own risk data. The agent automatically detects column structures.

### Adding Custom Tools
Extend the agent by adding new analysis tools:

```python
def custom_risk_analyzer(query: str) -> str:
    # Your custom logic here
    return "Custom analysis result"

# Add to agent tools
tools.append(Tool(
    name="custom_analyzer",
    description="Performs custom risk analysis",
    func=custom_risk_analyzer
))
```

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup
```bash
# Clone your fork
git clone https://github.com/yourusername/risk-management-ai-agent.git
cd risk-management-ai-agent

# Create development environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run tests (when available)
python -m pytest
```

## 📋 Requirements

- **Python**: 3.8 or higher
- **Dependencies**: See [requirements.txt](requirements.txt)
- **API Access**: OpenAI API or Azure OpenAI Service

## 🔐 Security

- Never commit `.env` files or API keys
- Use environment variables for sensitive data
- Follow security best practices for API key management

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- 📖 Check [AZURE_SETUP.md](AZURE_SETUP.md) for Azure setup help
- 💬 Open an issue for bug reports or feature requests
- 📧 Contact the maintainers for additional support

## 🚀 Deployment Options

### Local Development
```bash
python datapipelie_fast.py  # Quick testing
python datapipelie.py       # Full features
```

### Docker (Coming Soon)
```bash
docker build -t risk-agent .
docker run -e OPENAI_API_KEY=your-key risk-agent
```

### Cloud Deployment
- Deploy to Azure Container Instances
- Run on AWS Lambda with custom layers
- Deploy to Google Cloud Run

---

**⭐ If this project helps you, please give it a star!**
```

### Modifying the LLM
Change the model or parameters in `setup_llm()`:

```python
self.llm = ChatOpenAI(
    model_name="gpt-4",  # Use GPT-4 for better performance
    temperature=0.1,
    openai_api_key=self.openai_api_key
)
```

## Troubleshooting

### Common Issues:

1. **"No module named 'langchain'"**
   - Run: `pip install -r requirements.txt`

2. **"Invalid API key"**
   - Check your OpenAI API key is set correctly
   - Verify the key has sufficient credits

3. **"No data available"**  
   - Ensure the CSV file path is correct
   - Check CSV file permissions

4. **Memory issues with large datasets**
   - Reduce chunk_size in text_splitter
   - Use gpt-3.5-turbo instead of gpt-4

## Data Privacy
- All processing happens locally except OpenAI API calls
- Only risk descriptions are sent to OpenAI for analysis
- No data is stored permanently by OpenAI

## Next Steps
- Integrate with Streamlit for a web interface
- Add more sophisticated analysis tools
- Connect to databases for real-time data
- Add automated report generation