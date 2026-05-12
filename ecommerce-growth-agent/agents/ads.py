import random

class AdvertisingOptimizationAgent:
    def optimize_campaign(self, content_data):
        optimized = []
        for content in content_data:
            campaign = {
                "product_id": content["product_id"],
                "budget": random.randint(100, 500),
                "roi": round(random.uniform(1.2, 2.5), 2)
            }
            optimized.append(campaign)
        print("[AdvertisingOptimizationAgent] 优化广告投放:", optimized)
        return optimized
