import numpy as np
class InsightAgent:
    def __init__(self, config):
        self.config = config

    def generate_hypotheses(self, df, summary):
        # Very simple rule-based hypotheses
        hyps = []
        # 1. Audience fatigue: CTR declining over time for high-impression campaigns
        for camp, g in df.groupby('campaign_name'):
            g = g.sort_values('date')
            if len(g) < 3:
                continue
            ctr_trend = np.polyfit(range(len(g)), g['ctr'].fillna(0).values, 1)[0]
            if ctr_trend < -0.0005 and g['impressions'].sum() > 1000:
                hyps.append({
                    "campaign": camp,
                    "hypothesis": "Audience fatigue (CTR declining over time)",
                    "rationale": f"CTR trend negative ({ctr_trend:.6f}); Impressions={int(g['impressions'].sum())}",
                    "suggested_metrics": ["ctr","impressions","frequency"]
                })
        # 2. Low budget, high ROAS variability
        # compute campaign-level roas std
        roas_std = df.groupby('campaign_name')['roas'].std().fillna(0)
        for camp, std in roas_std.items():
            if std > 0.5:
                hyps.append({
                    "campaign": camp,
                    "hypothesis": "High ROAS variability (small sample or budget shifts)",
                    "rationale": f"ROAS std={std:.2f}",
                    "suggested_metrics": ["roas","spend"]
                })
        return hyps