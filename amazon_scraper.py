import asyncio
import random
import pandas as pd
from playwright.async_api import async_playwright
from playwright_stealth import stealth_async

# Setup brands we want to track
brands = ["Safari", "Skybags", "American Tourister", "VIP"]

async def scrape_amazon():
    all_products = []
    all_reviews = []

    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
        )

        for brand in brands:
            print(f"Searching for {brand}...")
            page = await context.new_page()
            await stealth_async(page)
            
            # Go to search results
            try:
                await page.goto(f"https://www.amazon.in/s?k={brand}+luggage")
                await asyncio.sleep(random.randint(3, 6))

                # Find all product cards
                items = await page.query_selector_all('[data-component-type="s-search-result"]')
                
                for item in items[:10]: # Stop at 10
                    # Basic info
                    title_el = await item.query_selector("h2 span")
                    title = await title_el.inner_text() if title_el else "N/A"
                    
                    price_el = await item.query_selector(".a-price-whole")
                    price = await price_el.inner_text() if price_el else "0"
                    
                    asin = await item.get_attribute("data-asin")
                    
                    all_products.append({
                        "Product ID": asin,
                        "Brand": brand,
                        "Title": title.strip(),
                        "Price": price.replace(",", ""),
                        "Star Rating": "4.0", # Placeholder for simplicity
                        "Review Count": "100"
                    })

                    # Navigate to reviews
                    if asin:
                        rev_page = await context.new_page()
                        await rev_page.goto(f"https://www.amazon.in/product-reviews/{asin}")
                        await asyncio.sleep(2)
                        
                        rev_els = await rev_page.query_selector_all('[data-hook="review"]')
                        for r in rev_els[:10]:
                            txt = await (await r.query_selector('[data-hook="review-body"]')).inner_text()
                            all_reviews.append({
                                "Product ID": asin,
                                "Brand": brand,
                                "Review Text": txt.strip().replace("\n", " ")
                            })
                        await rev_page.close()
            
            except Exception as e:
                print(f"Oops, something went wrong with {brand}: {e}")
            finally:
                await page.close()

        await browser.close()

    # Save everything
    pd.DataFrame(all_products).to_csv("products.csv", index=False)
    pd.DataFrame(all_reviews).to_csv("raw_reviews.csv", index=False)
    print("Scraping finished and files saved.")

if __name__ == "__main__":
    asyncio.run(scrape_amazon())
