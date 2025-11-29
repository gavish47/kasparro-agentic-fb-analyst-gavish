import random
class CreativeAgent:
    def __init__(self, config):
        self.config = config

    def generate(self, df, summary):
        low_ctr = df.groupby('campaign_name').agg({'impressions':'sum','clicks':'sum'}).reset_index()
        low_ctr['ctr'] = low_ctr['clicks']/low_ctr['impressions'].replace(0,1)
        candidates = low_ctr[low_ctr['ctr'] < self.config.get('low_ctr_threshold',0.02)]
        results = []
        for _, row in candidates.iterrows():
            camp = row['campaign_name']
            # pick some existing messages to ground suggestions
            existing = df[df['campaign_name']==camp]['creative_message'].dropna().unique().tolist()[:5]
            # create 3 suggestions
            for i in range(3):
                results.append({
                    "campaign": camp,
                    "suggested_creative": {
                        "headline": f"Limited Offer: Try our product now",
                        "body": f"Variant {i+1} inspired by: {existing[:2]}",
                        "cta": random.choice(["Shop Now","Learn More","Buy Now"])
                    },
                    "reason": "Short, urgency-driven headline + clearer CTA."
                })
        return results