import json

class MarketAnalysisAgent:
    def fetch_hot_products(self, top_n=3):
        with open('data/products.json', 'r', encoding='utf-8') as f:
            products = json.load(f)
        hot_products = sorted(products, key=lambda x: x["sales"], reverse=True)[:top_n]
        print("[MarketAnalysisAgent] 热销商品:", hot_products)
        return hot_products
