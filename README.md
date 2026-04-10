# Competitive Intelligence Dashboard: Luggage Brands (Amazon India)

## Executive Summary
This project is an end-to-end Competitive Intelligence platform designed to analyze the luggage market on Amazon India for four key brands: **Safari, Skybags, American Tourister, and VIP**. It leverages high-frequency web scraping, agentic AI for sentiment synthesis, and a modern web interface to provide strategic business insights.

The platform transforms raw customer reviews into actionable data, benchmarking product performance across key attributes like wheels, zippers, and material quality while the built-in Strategic Agent identifies market gaps and competitive advantages.

---

## Architecture

```mermaid
graph TD
    A[Amazon India] -->|Playwright Scraper| B[Raw Data: products.csv / raw_reviews.csv]
    B -->|Mock Data Fallback| C[Data Synthesis Engine]
    C -->|LangGraph + GPT-4o| D[Processed Data: processed_reviews.json]
    D --> E[FastAPI Backend]
    E -->|REST API| F[Streamlit Dashboard]
    F -->|Interactive UI| G[Strategic Business Insights]
```

---

## Setup Instructions

### 1. Environment Setup
Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 3. Configure API Keys
The platform requires an OpenAI API key for sentiment synthesis and strategic insight generation:
```bash
export OPENAI_API_KEY='your_api_key_here'
```

### 4. Run the Pipeline (Optional)
If you wish to re-generate data:
```bash
# Generate mock data if scraping is blocked
python3 mock_data_generator.py

# Process reviews with AI Agent
python3 review_synthesis.py
```

### 5. Start the Services
Launch the Backend (FastAPI):
```bash
python3 main.py
```

Launch the Frontend (Streamlit):
```bash
streamlit run app.py
```

---

## Analytical Methodology

### 1. LangGraph Sentiment Logic
The synthesis engine uses a directed graph to process reviews. Each review is passed through a "Synthesis Node" where a GPT-4o model analyzes the text contextually. Unlike simple star-rating analysis, this agent interprets nuance, sarcasm, and specific complaints to assign a sentiment score (1-10).

### 2. Aspect-Level Scoring
The AI extracts specific sentiment for critical luggage components: **Wheels, Handle, Material, Zipper, Size, and Durability**. This allows for granular benchmarking (e.g., "Safari leads in wheel durability, but Skybags has better zipper quality").

### 3. Anomaly & Trust Detection
The pipeline identifies `is_suspicious` reviews by looking for:
- Extreme emotional skew inconsistent with aspect scores.
- Repetitive spam patterns.
- Low-detail text with extreme ratings.

### 4. Value-for-Money Analysis
The agent is price-aware. A quality defect (e.g., a "flimsy handle") is penalized more heavily in a **Premium** price band (> ₹8,000) compared to the **Mass-Market** band, ensuring insights are grounded in consumer expectations.

---

## Tradeoffs and Limitations

- **Scraping Challenges**: Amazon employs aggressive bot detection. To mitigate this, the scraper uses `playwright-stealth` and user-agent rotation. However, a `mock_data_generator.py` is included to ensure the downstream analytics and UI can be fully demonstrated even if a permanent CAPTCHA block occurs.
- **LLM Cost**: Processing 500+ reviews via GPT-4o incurs costs. The pipeline is designed to be batch-processed and cached to optimize for performance and budget.

---

## Future Improvements

1. **Competitor Pricing Alerts**: Real-time monitoring of price drops across brands with automated Slack/Email notifications.
2. **Image Analysis**: Using Vision LLMs to analyze customer-uploaded photos for common breakage points or wear-and-tear patterns.
3. **Market Trend Prediction**: Time-series analysis of sentiment trends to predict which product lines are likely to see declining sales before they happen.
