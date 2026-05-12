class ContentGenerationAgent:
    def generate_content(self, competitor_data):
        generated = []
        for data in competitor_data:
            content = {
                "product_id": data["product_id"],
                "title": f"超值{data['keywords'][0]}商品",
                "description": "这款商品性价比高，用户好评如潮！",
                "short_video_script": f"开场展示产品，强调{data['keywords'][0]}特点。"
            }
            generated.append(content)
        print("[ContentGenerationAgent] 生成内容:", generated)
        return generated
