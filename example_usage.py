"""
Example script showing programmatic usage of the Risk Management Gen AI Agent
"""

import os
from datapipelie import RiskManagementAgent

def example_usage():
    """Example of how to use the Risk Management Agent programmatically"""
    
    # Configuration
    CSV_PATH = "/home/Yitadminuser07/Testing/risk_management_summary.csv"
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    if not OPENAI_API_KEY:
        print("❌ Please set your OPENAI_API_KEY environment variable")
        return
    
    # Initialize agent
    print("🤖 Initializing Risk Management Agent...")
    agent = RiskManagementAgent(CSV_PATH, OPENAI_API_KEY)
    
    # Example queries
    queries = [
        "What are the key statistics of the risk data?",
        "Show me the highest risk items",
        "Find risks related to financial or cost issues", 
        "What risks are from Sweden?",
        "Show me materialized risks",
        "What actions have been completed?"
    ]
    
    print("\n🔍 Running example queries...")
    print("=" * 60)
    
    for i, query in enumerate(queries, 1):
        print(f"\n📋 Query {i}: {query}")
        print("-" * 40)
        
        try:
            response = agent.chat(query)
            print(f"🤖 Response: {response}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 40)
    
    # Generate summary report
    print("\n📊 Summary Report:")
    print("=" * 60)
    summary = agent.get_summary_report()
    print(summary)

def batch_analysis():
    """Example of batch analysis on the risk data"""
    
    CSV_PATH = "/home/Yitadminuser07/Testing/risk_management_summary.csv"
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    if not OPENAI_API_KEY:
        print("❌ Please set your OPENAI_API_KEY environment variable")
        return
    
    agent = RiskManagementAgent(CSV_PATH, OPENAI_API_KEY)
    
    # Batch analysis queries
    analysis_queries = {
        "risk_overview": "Provide a comprehensive overview of the risk landscape",
        "financial_impact": "What are the financial implications of these risks?",
        "action_effectiveness": "How effective are the current risk mitigation actions?",
        "geographical_distribution": "What's the geographical distribution of risks?",
        "priority_recommendations": "What are your top 3 recommendations based on this data?"
    }
    
    results = {}
    
    print("🔍 Performing batch analysis...")
    for analysis_type, query in analysis_queries.items():
        print(f"\n📊 Analyzing: {analysis_type}")
        try:
            results[analysis_type] = agent.chat(query)
        except Exception as e:
            results[analysis_type] = f"Error: {e}"
    
    # Save results to file
    with open("risk_analysis_results.txt", "w", encoding="utf-8") as f:
        f.write("# Risk Management Analysis Results\n\n")
        for analysis_type, result in results.items():
            f.write(f"## {analysis_type.replace('_', ' ').title()}\n")
            f.write(f"{result}\n\n")
            f.write("-" * 50 + "\n\n")
    
    print("✅ Analysis complete! Results saved to 'risk_analysis_results.txt'")

if __name__ == "__main__":
    print("Risk Management Agent - Example Usage")
    print("=" * 50)
    
    # Run basic example
    example_usage()
    
    # Run batch analysis
    print("\n" + "=" * 50)
    batch_analysis()