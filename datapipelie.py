"""
Risk Management Gen AI Agent
A modern AI-powered agent for analyzing risk management data from CSV files.
Uses the latest LangChain patterns to avoid deprecated imports.
"""

import os
import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional
from datetime import datetime
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Modern LangChain imports (avoiding deprecated components)
from langchain_openai import ChatOpenAI, AzureChatOpenAI, OpenAIEmbeddings, AzureOpenAIEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

class RiskDataProcessor: 
        "faiss-cpu",
        "pandas",
        "numpy",
        "tiktoken",
        "python-dotenv"
"""
Modern Risk Management Gen AI Agent
A simplified, modern AI-powered agent for analyzing risk management data from CSV files.
Uses current LangChain patterns without deprecated components.
"""

import os
import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional
from datetime import datetime
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Modern LangChain imports (no deprecated components)
from langchain_openai import ChatOpenAI, AzureChatOpenAI, OpenAIEmbeddings, AzureOpenAIEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

class RiskDataProcessor:
    """Process and analyze risk management data"""
    
    def __init__(self, csv_path: str):
        """Initialize with CSV file path"""
        self.csv_path = csv_path
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load CSV data into pandas DataFrame"""
        try:
            self.df = pd.read_csv(self.csv_path)
            print(f"✅ Loaded {len(self.df)} risk records from {self.csv_path}")
            print(f"📊 Columns: {list(self.df.columns)}")
        except Exception as e:
            print(f"❌ Error loading CSV: {e}")
            return None
    
    def get_basic_stats(self) -> Dict[str, Any]:
        """Get basic statistics about the risk data"""
        if self.df is None:
            return {}
        
        stats = {
            "total_risks": len(self.df),
            "columns": list(self.df.columns),
        }
        
        # Add column-specific stats if columns exist
        if 'Country' in self.df.columns:
            stats["unique_countries"] = self.df['Country'].nunique()
            stats["countries"] = self.df['Country'].value_counts().head().to_dict()
        
        if 'Risk Status' in self.df.columns:
            stats["risk_statuses"] = self.df['Risk Status'].value_counts().to_dict()
        
        if 'Risk Type' in self.df.columns:
            stats["risk_types"] = self.df['Risk Type'].value_counts().to_dict()
        
        if 'Gross Risk Levels' in self.df.columns:
            stats["avg_gross_risk"] = round(self.df['Gross Risk Levels'].mean(), 2)
            stats["max_gross_risk"] = self.df['Gross Risk Levels'].max()
            stats["min_gross_risk"] = self.df['Gross Risk Levels'].min()
        
        return stats
    
    def search_risks(self, query: str, limit: int = 10) -> pd.DataFrame:
        """Search for risks containing specific text"""
        if self.df is None:
            return pd.DataFrame()
        
        # Define searchable columns
        text_columns = []
        possible_columns = ['Risk Title', 'Risk Description', 'Action Description', 'Action Title', 'Risk Type']
        
        for col in possible_columns:
            if col in self.df.columns:
                text_columns.append(col)
        
        if not text_columns:
            return pd.DataFrame()
        
        # Create a combined text field for searching
        combined_text = self.df[text_columns].fillna('').apply(
            lambda x: ' '.join(x.astype(str)), axis=1
        )
        
        # Case-insensitive search
        mask = combined_text.str.contains(query, case=False, na=False)
        return self.df[mask].head(limit)
    
    def get_high_risk_items(self, threshold: float = 20.0) -> pd.DataFrame:
        """Get risks above a certain risk level threshold"""
        if self.df is None:
            return pd.DataFrame()
        
        risk_col = None
        for col in ['Gross Risk Levels', 'Risk Level', 'Risk Score']:
            if col in self.df.columns:
                risk_col = col
                break
        
        if risk_col is None:
            return pd.DataFrame()
        
        return self.df[self.df[risk_col] >= threshold]
    
    def get_risks_by_status(self, status: str) -> pd.DataFrame:
        """Get risks filtered by status"""
        if self.df is None or 'Risk Status' not in self.df.columns:
            return pd.DataFrame()
        
        return self.df[self.df['Risk Status'].str.contains(status, case=False, na=False)]

class ModernRiskAgent:
    """Modern Gen AI Agent for Risk Management using current LangChain patterns"""
    
    def __init__(self, csv_path: str):
        """Initialize the Risk Management Agent"""
        self.csv_path = csv_path
        self.processor = RiskDataProcessor(csv_path)
        self.llm = None
        self.vectorstore = None
        self.qa_chain = None
        
        # Check Azure OpenAI configuration
        self.use_azure = self._check_azure_config()
        
        self._setup_llm()
        self._setup_vectorstore()
        self._setup_qa_chain()
    
    def _check_azure_config(self) -> bool:
        """Check if Azure OpenAI configuration is available"""
        azure_keys = [
            'AZURE_OPENAI_API_KEY',
            'AZURE_OPENAI_ENDPOINT', 
            'AZURE_OPENAI_DEPLOYMENT_NAME'
        ]
        return all(os.getenv(key) for key in azure_keys)
    
    def _setup_llm(self):
        """Setup the language model"""
        try:
            if self.use_azure:
                self.llm = AzureChatOpenAI(
                    deployment_name=os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME'),
                    openai_api_version=os.getenv('AZURE_OPENAI_API_VERSION', '2024-02-01'),
                    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
                    openai_api_key=os.getenv('AZURE_OPENAI_API_KEY'),
                    temperature=0.1
                )
                print("✅ Azure OpenAI LLM initialized successfully")
            else:
                openai_key = os.getenv('OPENAI_API_KEY')
                if not openai_key:
                    raise ValueError("No OpenAI API key found. Please set OPENAI_API_KEY or Azure OpenAI credentials in .env file")
                
                self.llm = ChatOpenAI(
                    model_name="gpt-3.5-turbo",
                    temperature=0.1,
                    openai_api_key=openai_key
                )
                print("✅ OpenAI LLM initialized successfully")
                
        except Exception as e:
            print(f"❌ Error setting up LLM: {e}")
            raise
    
    def _setup_vectorstore(self):
        """Setup vector store with risk data for semantic search"""
        try:
            if self.processor.df is None:
                return
            
            # Prepare documents from CSV data
            documents = []
            for _, row in self.processor.df.iterrows():
                # Get available columns
                title = row.get('Risk Title', row.get('Title', 'Unknown'))
                description = row.get('Risk Description', row.get('Description', ''))
                
                # Combine available text fields
                text_parts = [f"Risk: {title}"]
                if description and str(description) != 'nan':
                    text_parts.append(f"Description: {description}")
                
                for col in ['Action Title', 'Action Description', 'Risk Type', 'Country', 'Risk Status']:
                    if col in row and str(row[col]) != 'nan':
                        text_parts.append(f"{col}: {row[col]}")
                
                text_content = "\n".join(text_parts)
                
                metadata = {}
                for col in ['Risk ID', 'Country', 'Risk Status', 'Risk Type']:
                    if col in row:
                        metadata[col.lower().replace(' ', '_')] = row[col]
                
                doc = Document(page_content=text_content, metadata=metadata)
                documents.append(doc)
            
            # Split documents
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            split_docs = text_splitter.split_documents(documents)
            
            # Create embeddings
            if self.use_azure and os.getenv('AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT'):
                embeddings = AzureOpenAIEmbeddings(
                    deployment=os.getenv('AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT'),
                    openai_api_version=os.getenv('AZURE_OPENAI_API_VERSION', '2024-02-01'),
                    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
                    openai_api_key=os.getenv('AZURE_OPENAI_API_KEY')
                )
            else:
                embeddings = OpenAIEmbeddings(openai_api_key=os.getenv('OPENAI_API_KEY'))
            
            self.vectorstore = FAISS.from_documents(split_docs, embeddings)
            print(f"✅ Vector store created with {len(split_docs)} document chunks")
            
        except Exception as e:
            print(f"❌ Error setting up vector store: {e}")
    
    def _setup_qa_chain(self):
        """Setup the Q&A chain using modern LangChain patterns"""
        if not self.vectorstore or not self.llm:
            return
        
        # Create a retriever
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 5})
        
        # Create prompt template
        template = """You are a Risk Management AI Assistant. Use the following risk management data to answer the user's question.
        Be specific and provide relevant details from the data.

        Risk Data Context:
        {context}

        Question: {question}

        Answer: Provide a comprehensive analysis based on the risk data. Include specific risk IDs, titles, and relevant details."""
        
        prompt = ChatPromptTemplate.from_template(template)
        
        # Create the chain using modern LCEL (LangChain Expression Language)
        def format_docs(docs):
            return "\n\n".join([doc.page_content for doc in docs])
        
        self.qa_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        print("✅ Q&A chain setup complete")
    
    def analyze_query(self, query: str) -> str:
        """Analyze a user query about risk management data"""
        try:
            query_lower = query.lower()
            
            # Handle statistics requests
            if any(word in query_lower for word in ["statistics", "stats", "summary", "overview"]):
                stats = self.processor.get_basic_stats()
                return self._format_statistics(stats)
            
            # Handle high risk queries
            elif any(word in query_lower for word in ["high risk", "highest risk", "critical"]):
                high_risks = self.processor.get_high_risk_items()
                return self._format_risk_results(high_risks, "High Risk Items")
            
            # Handle status queries
            elif any(word in query_lower for word in ["materialized", "completed", "closed", "open"]):
                for status_word in ["materialized", "completed", "closed", "open"]:
                    if status_word in query_lower:
                        results = self.processor.get_risks_by_status(status_word)
                        return self._format_risk_results(results, f"Risks with '{status_word}' status")
            
            # Handle search queries
            elif any(word in query_lower for word in ["find", "search", "show", "list"]):
                # Extract search terms
                search_terms = query.replace("find", "").replace("search", "").replace("show", "").replace("list", "").strip()
                results = self.processor.search_risks(search_terms)
                return self._format_risk_results(results, f"Search results for '{search_terms}'")
            
            # Use semantic search for other queries
            elif self.qa_chain:
                return self.qa_chain.invoke(query)
            
            # Fallback to text search
            else:
                results = self.processor.search_risks(query)
                return self._format_risk_results(results, f"Results for '{query}'")
                
        except Exception as e:
            return f"❌ Error analyzing query: {str(e)}"
    
    def _format_statistics(self, stats: Dict[str, Any]) -> str:
        """Format statistics for display"""
        output = ["📊 Risk Management Statistics", "=" * 40]
        
        if "total_risks" in stats:
            output.append(f"Total Risks: {stats['total_risks']}")
        
        if "unique_countries" in stats:
            output.append(f"Countries: {stats['unique_countries']}")
        
        if "risk_statuses" in stats:
            output.append("\n🔄 Risk Statuses:")
            for status, count in stats['risk_statuses'].items():
                output.append(f"  • {status}: {count}")
        
        if "risk_types" in stats:
            output.append("\n📋 Risk Types:")
            for risk_type, count in list(stats['risk_types'].items())[:5]:
                output.append(f"  • {risk_type}: {count}")
        
        if "avg_gross_risk" in stats:
            output.append(f"\n📈 Average Gross Risk Level: {stats['avg_gross_risk']}")
            output.append(f"📈 Max Risk Level: {stats.get('max_gross_risk', 'N/A')}")
        
        return "\n".join(output)
    
    def _format_risk_results(self, df: pd.DataFrame, title: str) -> str:
        """Format risk analysis results for display"""
        if df.empty:
            return f"No results found for: {title}"
        
        output = [f"🎯 {title}", "=" * 50]
        output.append(f"Found {len(df)} risk(s)")
        
        # Display key columns if they exist
        display_columns = []
        for col in ['Risk ID', 'Risk Title', 'Risk Status', 'Risk Type', 'Country', 'Gross Risk Levels']:
            if col in df.columns:
                display_columns.append(col)
        
        if display_columns:
            output.append("\n" + df[display_columns].head(10).to_string(index=False))
        else:
            output.append("\n" + df.head(10).to_string(index=False))
        
        if len(df) > 10:
            output.append(f"\n... and {len(df) - 10} more results")
            
        return "\n".join(output)
    
    def chat(self):
        """Start an interactive chat session"""
        print("\n" + "="*60)
        print("🤖 Risk Management AI Assistant")
        print("="*60)
        print("\nI can help you analyze your risk management data!")
        print("\nTry asking:")
        print("• 'Show me statistics'")
        print("• 'Find high risk items'") 
        print("• 'What risks are materialized?'")
        print("• 'Search for financial risks'")
        print("• 'Show me Swedish risks'")
        print("\nType 'quit' to exit")
        print("-" * 60)
        
        while True:
            try:
                user_input = input("\n💬 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye! Thanks for using the Risk Management AI Assistant!")
                    break
                
                if not user_input:
                    print("Please enter a question or type 'quit' to exit.")
                    continue
                
                print("\n🤖 Assistant: ", end="")
                response = self.analyze_query(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")

def main():
    """Main function to run the Risk Management Agent"""
    
    # Check for CSV file
    csv_path = "risk_management_summary.csv"
    if not os.path.exists(csv_path):
        print(f"❌ CSV file '{csv_path}' not found in current directory")
        print("Please ensure your CSV file is named 'risk_management_summary.csv'")
        return
    
    # Check for environment variables
    if not any([os.getenv('OPENAI_API_KEY'), 
               all([os.getenv('AZURE_OPENAI_API_KEY'), 
                   os.getenv('AZURE_OPENAI_ENDPOINT'),
                   os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME')])]):
        print("❌ No API keys found!")
        print("Please set up your .env file with either:")
        print("1. OPENAI_API_KEY=your-openai-key")
        print("2. Azure OpenAI credentials (see AZURE_SETUP.md)")
        return
    
    try:
        # Initialize and run the agent
        agent = ModernRiskAgent(csv_path)
        agent.chat()
        
    except Exception as e:
        print(f"❌ Error initializing agent: {e}")

if __name__ == "__main__":
    main()