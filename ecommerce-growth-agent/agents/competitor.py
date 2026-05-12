import random

class CompetitorAnalysisAgent:
    def analyze_competitors(self, products):
        analysis = []
        for product in products:
            competitors = {
                "product_id": product["id"],
                "avg_price": product["price"] * random.uniform(0.9, 1.1),
                "keywords": ["高性价比", "爆款"],
                "common_reviews": ["续航强", "操作简单", "性价比高"]
            }
            analysis.append(competitors)
        print("[CompetitorAnalysisAgent] 竞品分析:", analysis)
        return analysis
