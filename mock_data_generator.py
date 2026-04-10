import pandas as pd
import random
import uuid
from datetime import datetime

# Simple lists for generation
brands = ["Safari", "Skybags", "American Tourister", "VIP"]
types = ["Hard-sided Suitcase", "Soft-sided", "Backpack", "Duffle Bag"]
colors = ["Blue", "Black", "Silver", "Red", "Navy"]

def create_mock_files():
    products = []
    reviews = []

    for b in brands:
        # Create 10ish products for each brand
        for i in range(10):
            pid = str(uuid.uuid4())[:8]
            t = random.choice(types)
            name = f"{b} {t} - {random.choice(colors)}"
            
            # Pricing logic
            list_p = random.randint(4000, 12000)
            disc = random.randint(30, 65)
            price = int(list_p * (1 - disc/100))
            
            products.append({
                "Product ID": pid,
                "Brand": b,
                "Title": name,
                "Price": price,
                "List Price": list_p,
                "Discount Percentage": f"{disc}%",
                "Star Rating": round(random.uniform(3.5, 4.7), 1),
                "Review Count": random.randint(50, 2000)
            })

            # Create random reviews
            for j in range(random.randint(12, 15)):
                rev_options = [
                    "Great bag, very sturdy.", "Zipper broke on first trip :(", 
                    "Wheels are smooth.", "Best for cabin use.", "Amazing quality for the price.",
                    "The handle feels flimsy.", "Spacious but a bit heavy.", "Love the color."
                ]
                reviews.append({
                    "Product ID": pid,
                    "Brand": b,
                    "Review Rating": random.randint(1, 5),
                    "Review Text": random.choice(rev_options),
                    "Date": datetime.now().strftime("%Y-%m-%d")
                })

    # Save to CSV
    pd.DataFrame(products).to_csv("products.csv", index=False)
    pd.DataFrame(reviews).to_csv("raw_reviews.csv", index=False)
    print(f"Done! Created {len(products)} products and {len(reviews)} reviews.")

if __name__ == "__main__":
    create_mock_files()
