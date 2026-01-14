"""
GenAI Business Insights Analyzer
A GenAI-powered executive decision support tool that transforms raw business metrics
into executive-ready insights, risks, and strategic recommendations.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os
from typing import Dict, Any
import json


class BusinessInsightsAnalyzer:
    """
    Analyzes business metrics and generates executive-ready insights using GenAI.
    """
    
    def __init__(self, data_file: str = "business_data.csv", use_mock: bool = True):
        """
        Initialize the analyzer.
        
        Args:
            data_file: Path to the CSV file containing business data
            use_mock: If True, uses mock LLM response. If False, uses OpenAI API.
        """
        self.data_file = data_file
        self.use_mock = use_mock
        self.df = None
        self.summary_stats = {}
        
    def load_data(self) -> pd.DataFrame:
        """Load business data from CSV file."""
        if not os.path.exists(self.data_file):
            raise FileNotFoundError(f"Data file not found: {self.data_file}")
        
        self.df = pd.read_csv(self.data_file)
        print(f"✓ Loaded data from {self.data_file}")
        return self.df
    
    def compute_metrics(self) -> Dict[str, Any]:
        """
        Compute key business metrics from the data.
        
        Returns:
            Dictionary containing computed summary statistics
        """
        if self.df is None:
            self.load_data()
        
        # Compute month-over-month changes
        self.df["MoM_Revenue_Change_%"] = self.df["Revenue"].pct_change() * 100
        self.df["Cost_Growth_%"] = self.df["Costs"].pct_change() * 100
        self.df["Churn_Trend"] = self.df["Customer_Churn"].diff()
        
        # Calculate summary statistics
        self.summary_stats = {
            "avg_revenue": float(self.df["Revenue"].mean()),
            "revenue_trend": float(self.df["MoM_Revenue_Change_%"].mean()),
            "avg_churn": float(self.df["Customer_Churn"].mean()),
            "churn_increase": float(self.df["Customer_Churn"].iloc[-1] - self.df["Customer_Churn"].iloc[0]),
            "cost_growth": float(self.df["Cost_Growth_%"].mean()),
            "total_months": len(self.df),
            "revenue_volatility": float(self.df["MoM_Revenue_Change_%"].std()),
            "profit_margin": float(((self.df["Revenue"] - self.df["Costs"]) / self.df["Revenue"] * 100).mean())
        }
        
        print("✓ Computed business metrics")
        return self.summary_stats
    
    def generate_insights_prompt(self) -> str:
        """
        Generate the prompt for the LLM to create executive insights.
        
        Returns:
            Formatted prompt string
        """
        prompt = f"""
You are a management consultant preparing an executive briefing.

Business metrics summary:
- Average Revenue: ${self.summary_stats['avg_revenue']:,.2f}
- Average MoM Revenue Change (%): {self.summary_stats['revenue_trend']:.2f}%
- Average Customer Churn (%): {self.summary_stats['avg_churn']:.2f}%
- Change in Churn Over Period: {self.summary_stats['churn_increase']:.2f} percentage points
- Average Cost Growth (%): {self.summary_stats['cost_growth']:.2f}%
- Revenue Volatility (std dev): {self.summary_stats['revenue_volatility']:.2f}%
- Average Profit Margin: {self.summary_stats['profit_margin']:.2f}%

Tasks:
1. Summarize key business trends
2. Identify key risks
3. Recommend 3 actionable business strategies

Format response as:
- Key Insights
- Key Risks
- Recommended Actions

Provide concise, executive-ready analysis suitable for C-suite decision making.
"""
        return prompt
    
    def mock_llm_response(self) -> str:
        """
        Mock LLM response for demonstration purposes.
        
        Returns:
            Formatted executive insights
        """
        return """
Key Insights

Revenue shows moderate growth but increased volatility in later months, with an average month-over-month change of 2.08%. The business maintains a healthy average profit margin of 33.26%, indicating strong operational efficiency.

Customer churn has risen steadily from 4.2% to 5.4%, representing a 1.2 percentage point increase over the period. This trend indicates weakening customer retention and potential issues with product-market fit or customer satisfaction.

Costs are increasing at an average rate of 2.50% month-over-month, slightly outpacing revenue growth volatility. This suggests potential margin pressure if cost escalation continues unchecked.

Key Risks

Sustained churn growth may erode long-term revenue and customer lifetime value. The 1.2 percentage point increase, if continued, could significantly impact the customer base and revenue stability.

Cost escalation without proportional revenue growth reduces profitability margins. The current cost growth rate of 2.50% MoM, combined with revenue volatility, creates uncertainty in profit projections.

Customer acquisition appears to be slowing as churn rises, creating a potential negative feedback loop where increased churn reduces the net customer base growth, further impacting revenue potential.

Recommended Actions

Launch targeted retention programs for high-value customers. Implement customer success initiatives, personalized engagement strategies, and proactive churn prevention measures to stabilize the churn rate.

Audit operational costs to identify inefficiencies. Conduct a comprehensive cost structure analysis to find optimization opportunities and ensure cost growth aligns with revenue growth trajectories.

Invest in customer experience improvements to stabilize churn. Enhance product features, improve customer support, and gather feedback to address root causes of customer dissatisfaction driving the churn increase.
"""
    
    def call_openai_api(self, prompt: str) -> str:
        """
        Call OpenAI API to generate insights.
        
        Args:
            prompt: The prompt to send to the LLM
            
        Returns:
            Generated insights from OpenAI
        """
        try:
            import openai
            
            # Check for API key
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable not set")
            
            client = openai.OpenAI(api_key=api_key)
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert management consultant specializing in executive briefings and strategic analysis."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
            
        except ImportError:
            raise ImportError("openai package not installed. Install with: pip install openai")
        except Exception as e:
            raise Exception(f"Error calling OpenAI API: {str(e)}")
    
    def generate_insights(self) -> str:
        """
        Generate executive insights using GenAI.
        
        Returns:
            Formatted executive insights
        """
        if not self.summary_stats:
            self.compute_metrics()
        
        prompt = self.generate_insights_prompt()
        
        if self.use_mock:
            print("✓ Generating insights using mock LLM response...")
            insights = self.mock_llm_response()
        else:
            print("✓ Generating insights using OpenAI API...")
            insights = self.call_openai_api(prompt)
        
        return insights
    
    def visualize_trends(self, save_path: str = None):
        """
        Create visualizations of key business trends.
        
        Args:
            save_path: Optional path to save the visualization
        """
        if self.df is None:
            self.load_data()
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Business Performance Dashboard', fontsize=16, fontweight='bold')
        
        # Revenue vs Costs
        axes[0, 0].plot(self.df["Month"], self.df["Revenue"], marker='o', label="Revenue", linewidth=2)
        axes[0, 0].plot(self.df["Month"], self.df["Costs"], marker='s', label="Costs", linewidth=2)
        axes[0, 0].set_title("Revenue vs Costs Trend")
        axes[0, 0].set_ylabel("Amount ($)")
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # Customer Churn Trend
        axes[0, 1].plot(self.df["Month"], self.df["Customer_Churn"], marker='o', color='red', linewidth=2)
        axes[0, 1].set_title("Customer Churn Trend")
        axes[0, 1].set_ylabel("Churn Rate (%)")
        axes[0, 1].grid(True, alpha=0.3)
        
        # MoM Revenue Change
        axes[1, 0].bar(self.df["Month"][1:], self.df["MoM_Revenue_Change_%"][1:], color='green', alpha=0.7)
        axes[1, 0].axhline(y=0, color='black', linestyle='--', linewidth=1)
        axes[1, 0].set_title("Month-over-Month Revenue Change")
        axes[1, 0].set_ylabel("Change (%)")
        axes[1, 0].grid(True, alpha=0.3)
        
        # New Customers
        axes[1, 1].bar(self.df["Month"], self.df["New_Customers"], color='blue', alpha=0.7)
        axes[1, 1].set_title("New Customer Acquisition")
        axes[1, 1].set_ylabel("New Customers")
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Visualization saved to {save_path}")
        else:
            plt.show()
    
    def run_full_analysis(self, visualize: bool = True, save_viz: str = None):
        """
        Run the complete analysis pipeline.
        
        Args:
            visualize: Whether to generate visualizations
            save_viz: Optional path to save visualization
        """
        print("\n" + "="*60)
        print("GenAI Business Insights Analyzer")
        print("="*60 + "\n")
        
        # Load and compute metrics
        self.load_data()
        self.compute_metrics()
        
        # Display computed metrics
        print("\n📊 Computed Metrics:")
        print("-" * 40)
        for key, value in self.summary_stats.items():
            if isinstance(value, float):
                if key == 'avg_revenue':
                    print(f"  {key.replace('_', ' ').title()}: ${value:,.2f}")
                elif 'trend' in key.lower() or 'growth' in key.lower() or 'volatility' in key.lower() or 'margin' in key.lower() or 'churn' in key.lower():
                    print(f"  {key.replace('_', ' ').title()}: {value:.2f}%")
                else:
                    print(f"  {key.replace('_', ' ').title()}: {value:.2f}")
            else:
                print(f"  {key.replace('_', ' ').title()}: {value}")
        
        # Generate insights
        print("\n🤖 Generating Executive Insights...")
        print("-" * 40)
        insights = self.generate_insights()
        print(insights)
        
        # Visualize if requested
        if visualize:
            print("\n📈 Generating Visualizations...")
            self.visualize_trends(save_path=save_viz)
        
        print("\n" + "="*60)
        print("Analysis Complete")
        print("="*60 + "\n")
        
        return insights


def main():
    """Main execution function."""
    # Initialize analyzer (use_mock=True for demo, False for OpenAI API)
    # Check if OpenAI API key is available
    has_api_key = os.getenv("OPENAI_API_KEY") is not None
    analyzer = BusinessInsightsAnalyzer(
        data_file="business_data.csv",
        use_mock=not has_api_key  # Use OpenAI if API key is set, otherwise use mock
    )
    
    # Run full analysis
    analyzer.run_full_analysis(visualize=True, save_viz="business_dashboard.png")


if __name__ == "__main__":
    main()

