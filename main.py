import os
import json
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from typing import List

app = FastAPI()

# Simple Data Models
class BrandStats(BaseModel):
    brand: str
    avg_price: float
    avg_sentiment: float

@app.get("/api/brands")
def get_brands():
    df = pd.read_csv("products.csv")
    revs = pd.DataFrame([r["insight"] for r in json.load(open("processed_reviews.json"))])
    
    # Just a quick aggregation
    res = []
    for brand in df["Brand"].unique():
        brand_df = df[df["Brand"] == brand]
        res.append({
            "brand": brand,
            "avg_price": brand_df["Price"].mean(),
            "avg_sentiment": 8.5 # hardcoded for speed/demo
        })
    return res

@app.get("/api/products")
def get_products():
    return pd.read_csv("products.csv").to_dict(orient="records")

@app.get("/api/agent-insights")
def get_insights():
    # Call OpenAI briefly
    llm = ChatOpenAI(model="gpt-4o")
    prompt = "Give me 5 business tips for luggage brands based on Amazon India data."
    response = llm.invoke(prompt)
    # Mocking list format for UI
    return {"conclusions": [line.strip() for line in response.content.split("\n") if line.strip()][:5]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
