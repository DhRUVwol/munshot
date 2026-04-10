import os
import json
import pandas as pd
from typing import List, Optional
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END

# --- Schema ---

class ReviewInsight(BaseModel):
    overall_sentiment: int = Field(..., ge=1, le=10)
    aspects: dict = Field(default_factory=dict)
    pros: List[str]
    cons: List[str]
    is_suspicious: bool
    reasoning: str

class State(BaseModel):
    review: str
    price: float
    insight: Optional[ReviewInsight] = None

# --- Logic ---

def analyze_review(state: State):
    llm = ChatOpenAI(model="gpt-4o", temperature=0).with_structured_output(ReviewInsight)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Analyze this luggage review. Context: Price is {price} INR."),
        ("user", "{review}")
    ])
    
    chain = prompt | llm
    result = chain.invoke({"price": state.price, "review": state.review})
    return {"insight": result}

# Build the Graph
builder = StateGraph(State)
builder.add_node("analyze", analyze_review)
builder.set_entry_point("analyze")
builder.add_edge("analyze", END)
graph = builder.compile()

def run_synthesis():
    df_p = pd.read_csv("products.csv")
    df_r = pd.read_csv("raw_reviews.csv")
    
    # Simple merge
    df = df_r.merge(df_p[['Product ID', 'Price']], on='Product ID', how='left')
    
    results = []
    for i, row in df.head(20).iterrows():
        print(f"Processing review {i+1}...")
        try:
            output = graph.invoke({"review": row['Review Text'], "price": row['Price']})
            results.append({
                "product_id": row['Product ID'],
                "review_text": row['Review Text'],
                "insight": output['insight'].dict()
            })
        except Exception as e:
            print(f"Failed: {e}")

    with open("processed_reviews.json", "w") as f:
        json.dump(results, f, indent=2)
    print("All done!")

if __name__ == "__main__":
    run_synthesis()
