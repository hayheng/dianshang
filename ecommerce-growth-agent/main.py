from agents.market import MarketAnalysisAgent
from agents.competitor import CompetitorAnalysisAgent
from agents.content import ContentGenerationAgent
from agents.ads import AdvertisingOptimizationAgent

def main():
    print("=== 电商智能增长 Agent 系统启动 ===")

    market_agent = MarketAnalysisAgent()
    competitor_agent = CompetitorAnalysisAgent()
    content_agent = ContentGenerationAgent()
    ad_agent = AdvertisingOptimizationAgent()

    hot_products = market_agent.fetch_hot_products()
    competitor_data = competitor_agent.analyze_competitors(hot_products)
    content_data = content_agent.generate_content(competitor_data)
    ad_agent.optimize_campaign(content_data)

    print("=== 系统运行完成 ===")

if __name__ == "__main__":
    main()
