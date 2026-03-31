"""
Risk Management Gen AI Agent - FAST VERSION
A streamlined AI-powered agent for analyzing risk management data from CSV files.
Optimized for immediate use without vector store initialization delays.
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

# Modern LangChain imports
from langchain_openai import ChatOpenAI, AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

class FastRiskAnalyzer:
    """Fast Risk Management AI Agent without vector store delays"""
    
    def __init__(self, csv_file_path: str):
        """Initialize the fast risk analyzer."""
        self.csv_file_path = csv_file_path
        self.df = None
        self.llm = None
        self.load_data()
        self.initialize_llm()

    def load_data(self):
        """Load and validate the CSV data."""
        try:
            self.df = pd.read_csv(self.csv_file_path)
            print(f"✅ Loaded {len(self.df)} risk records from {os.path.basename(self.csv_file_path)}")
            print(f"📊 Columns: {self.df.columns.tolist()}")
            
            # Basic data info
            print(f"📈 Data Shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
            
        except Exception as e:
            print(f"❌ Error loading CSV: {e}")
            raise

    def initialize_llm(self):
        """Initialize the LLM (Azure OpenAI or OpenAI)."""
        try:
            # Try Azure OpenAI first
            azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
            azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT") 
            azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
            
            if azure_api_key and azure_endpoint and azure_deployment:
                self.llm = AzureChatOpenAI(
                    api_key=azure_api_key,
                    azure_endpoint=azure_endpoint,
                    deployment_name=azure_deployment,
                    api_version="2024-02-15-preview",
                    temperature=0,
                    model_version="2024-05-13"
                )
                print("✅ Azure OpenAI LLM initialized successfully")
            else:
                # Fallback to OpenAI
                openai_api_key = os.getenv("OPENAI_API_KEY")
                if openai_api_key:
                    self.llm = ChatOpenAI(
                        api_key=openai_api_key,
                        model="gpt-4o",
                        temperature=0
                    )
                    print("✅ OpenAI LLM initialized successfully")
                else:
                    raise ValueError("❌ No valid API keys found. Please configure Azure OpenAI or OpenAI credentials.")
                    
        except Exception as e:
            print(f"❌ Error initializing LLM: {e}")
            raise

    def get_data_summary(self) -> str:
        """Get a statistical summary of the data."""
        if self.df is None:
            return "No data loaded"
        
        summary = []
        summary.append(f"📋 **Dataset Overview**")
        summary.append(f"• Total Records: {len(self.df)}")
        summary.append(f"• Total Columns: {len(self.df.columns)}")
        summary.append(f"• Date Range: {self.df['Risk Identification Date'].min()} to {self.df['Risk Identification Date'].max()}" if 'Risk Identification Date' in self.df.columns else "")
        
        # Risk Status breakdown
        if 'Risk Status' in self.df.columns:
            status_counts = self.df['Risk Status'].value_counts()
            summary.append(f"\n📊 **Risk Status Distribution:**")
            for status, count in status_counts.items():
                summary.append(f"• {status}: {count} ({count/len(self.df)*100:.1f}%)")
        
        # Country breakdown  
        if 'Country' in self.df.columns:
            country_counts = self.df['Country'].value_counts().head(10)
            summary.append(f"\n🌍 **Top Countries by Risk Count:**")
            for country, count in country_counts.items():
                summary.append(f"• {country}: {count} risks")
        
        # Risk Levels
        if 'Gross Risk Levels' in self.df.columns:
            risk_levels = self.df['Gross Risk Levels'].value_counts()
            summary.append(f"\n⚠️ **Risk Level Distribution:**")
            for level, count in risk_levels.items():
                summary.append(f"• {level}: {count} risks")

        return "\n".join(summary)

    def search_risks(self, query: str, max_results: int = 10) -> pd.DataFrame:
        """Search for risks based on query terms."""
        if self.df is None:
            return pd.DataFrame()
        
        # Convert query to lowercase for case-insensitive search
        query_lower = query.lower()
        
        # Search across key text columns
        search_cols = ['Risk Title', 'Risk Description', 'Country', 'Classification', 'Risk Type']
        search_cols = [col for col in search_cols if col in self.df.columns]
        
        mask = pd.Series(False, index=self.df.index)
        
        for col in search_cols:
            mask |= self.df[col].astype(str).str.lower().str.contains(query_lower, na=False)
        
        results = self.df[mask].head(max_results)
        return results

    def filter_risks(self, **filters) -> pd.DataFrame:
        """Filter risks by specific criteria."""
        if self.df is None:
            return pd.DataFrame()
        
        filtered_df = self.df.copy()
        
        for column, value in filters.items():
            if column in filtered_df.columns:
                if isinstance(value, str):
                    # Case-insensitive string matching
                    mask = filtered_df[column].astype(str).str.lower().str.contains(value.lower(), na=False)
                    filtered_df = filtered_df[mask]
                else:
                    # Exact matching for non-strings
                    filtered_df = filtered_df[filtered_df[column] == value]
        
        return filtered_df

    def analyze_query(self, user_query: str) -> str:
        """Analyze user query and provide intelligent response."""
        
        # Create analysis prompt
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert risk management analyst. You have access to a dataset with {total_records} risk records containing these columns: {columns}

Your task is to analyze the user's query and provide helpful insights about the risk data. You can:
1. Answer questions about risk statistics and trends
2. Explain risk management concepts 
3. Provide analysis of risk patterns
4. Suggest risk mitigation strategies

Always be concise, actionable, and data-driven in your responses."""),
            
            ("human", """
Data Summary:
{data_summary}

User Query: {user_query}

Please provide a helpful response that addresses the user's question about our risk management data.
""")
        ])

        # Get data context
        data_summary = self.get_data_summary()
        
        # Generate response
        chain = prompt | self.llm | StrOutputParser()
        
        try:
            response = chain.invoke({
                "total_records": len(self.df),
                "columns": ", ".join(self.df.columns.tolist()),
                "data_summary": data_summary,
                "user_query": user_query
            })
            return response
            
        except Exception as e:
            return f"❌ Error analyzing query: {e}"

    def get_high_risk_items(self, limit: int = 10) -> pd.DataFrame:
        """Get high-risk items from the dataset."""
        if 'Gross Risk Levels' in self.df.columns:
            high_risk = self.df[self.df['Gross Risk Levels'].isin(['High', 'Very High', 'Critical'])]
            return high_risk.head(limit)
        return pd.DataFrame()

    def run_interactive_chat(self):
        """Run interactive chat interface."""
        print("\n" + "="*60)
        print("🤖 FAST RISK MANAGEMENT AI AGENT")
        print("="*60)
        print("🚀 Ready for questions about your risk data!")
        print("💡 Try asking:")
        print("   • 'Show me high-risk items'")
        print("   • 'What are the key risk trends?'") 
        print("   • 'Find risks related to finance'")
        print("   • 'Statistics for Swedish country'")
        print("   • 'Show summary of the data'")
        print("\nType 'quit' to exit")
        print("-" * 60)

        while True:
            try:
                user_input = input("\n💬 Your Question: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 Thanks for using the Risk Management AI Agent!")
                    break
                
                if not user_input:
                    continue

                print("\n🔍 Analyzing your query...")
                
                # Handle special commands
                if 'high risk' in user_input.lower():
                    high_risks = self.get_high_risk_items(5)
                    if not high_risks.empty:
                        print(f"\n📊 **Top {len(high_risks)} High-Risk Items:**")
                        for idx, row in high_risks.iterrows():
                            print(f"\n🔴 **{row.get('Risk Title', 'N/A')}**")
                            print(f"   Country: {row.get('Country', 'N/A')}")
                            print(f"   Risk Level: {row.get('Gross Risk Levels', 'N/A')}")
                            print(f"   Status: {row.get('Risk Status', 'N/A')}")
                    else:
                        print("No high-risk items found in current data.")
                
                elif 'summary' in user_input.lower() or 'overview' in user_input.lower():
                    print(f"\n{self.get_data_summary()}")
                
                else:
                    # Use LLM for general analysis
                    response = self.analyze_query(user_input)
                    print(f"\n🤖 **Analysis:**\n{response}")

            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")

def main():
    """Main function to run the Fast Risk Management Agent."""
    try:
        # Initialize the agent
        csv_file = "risk_management_summary.csv"
        
        if not os.path.exists(csv_file):
            print(f"❌ CSV file '{csv_file}' not found!")
            return
        
        print("🚀 Initializing Fast Risk Management AI Agent...")
        agent = FastRiskAnalyzer(csv_file)
        
        # Run interactive chat
        agent.run_interactive_chat()
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()