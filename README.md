# GenAI Business Insights Analyzer

A GenAI-powered executive decision support tool that transforms raw business metrics into executive-ready insights, risks, and strategic recommendations.

## 🎯 Project Positioning

This is **NOT** a data analysis project. This is a **GenAI-powered executive decision support tool** designed for consulting-grade business intelligence.

**The Problem:** Executives have operational data, but lack time to extract insights, risks, and actions. This tool automatically analyzes business metrics and uses GenAI to convert raw numbers into executive-ready insights.

## 🛠 Features

- **Automated Metric Computation**: Calculates key business metrics including:
  - Month-over-month revenue changes
  - Cost growth trends
  - Customer churn analysis
  - Profit margin calculations
  - Revenue volatility metrics

- **GenAI-Powered Insights**: Uses advanced language models to generate:
  - Key business insights
  - Risk identification
  - Actionable strategic recommendations

- **Executive-Ready Output**: Formats analysis in consulting-grade format suitable for C-suite presentations

- **Visual Analytics**: Generates comprehensive dashboards showing:
  - Revenue vs Costs trends
  - Customer churn patterns
  - Month-over-month changes
  - Customer acquisition metrics

## 📋 Requirements

- Python 3.8+
- pandas
- matplotlib
- openai (optional, for real API integration)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Data

Ensure `business_data.csv` is in the project directory with the following format:

```csv
Month,Revenue,Costs,Customer_Churn,New_Customers
Jan,120000,80000,4.2,120
Feb,125000,82000,4.5,110
...
```

### 3. Run Analysis

**Using Mock LLM (Default - No API Key Required):**

```bash
python business_insights_analyzer.py
```

**Using OpenAI API:**

1. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

2. Modify the script to use OpenAI:
   ```python
   analyzer = BusinessInsightsAnalyzer(
       data_file="business_data.csv",
       use_mock=False  # Use OpenAI API
   )
   ```

## 📊 Output

The tool generates:

1. **Computed Metrics**: Key business statistics and trends
2. **Executive Insights**: AI-generated analysis including:
   - Key Insights
   - Key Risks
   - Recommended Actions
3. **Visual Dashboard**: Multi-panel visualization saved as `business_dashboard.png`

## 🏗 Architecture

```
BusinessInsightsAnalyzer
├── load_data()              # Load CSV data
├── compute_metrics()         # Calculate business metrics
├── generate_insights()       # GenAI-powered insight generation
└── visualize_trends()        # Create executive dashboards
```

## 💼 Use Cases

- **Executive Briefings**: Quick transformation of operational data into strategic insights
- **Monthly Business Reviews**: Automated analysis of key performance indicators
- **Risk Assessment**: Proactive identification of business risks
- **Strategic Planning**: Data-driven recommendation generation

## 🔧 Customization

### Adding Custom Metrics

Extend the `compute_metrics()` method to add domain-specific calculations:

```python
self.summary_stats["custom_metric"] = your_calculation()
```

### Customizing LLM Prompts

Modify `generate_insights_prompt()` to tailor the analysis style or add industry-specific context.

### Visualization Customization

Adjust `visualize_trends()` to add or modify chart types based on your needs.

## 📝 Example Output

```
Key Insights

Revenue shows moderate growth but increased volatility in later months.
Customer churn has risen steadily, indicating weakening retention.
Costs are increasing faster than revenue, pressuring margins.

Key Risks

Sustained churn growth may erode long-term revenue.
Cost escalation without proportional revenue growth reduces profitability.

Recommended Actions

Launch targeted retention programs for high-value customers.
Audit operational costs to identify inefficiencies.
Invest in customer experience improvements to stabilize churn.
```

## 🎓 Consulting Alignment

This project demonstrates:

- **AI in Consulting**: Practical application of GenAI for business intelligence
- **Executive Dashboards**: Transformation of data into decision-ready formats
- **Decision Intelligence**: Automated insight extraction and recommendation generation
- **Strategy Enablement**: Data-driven strategic planning support

## 📄 License

This project is provided as-is for demonstration and educational purposes.

## 🤝 Contributing

This is a demonstration project. For production use, consider:
- Adding data validation
- Implementing error handling
- Adding unit tests
- Creating a web interface
- Integrating with data warehouses

