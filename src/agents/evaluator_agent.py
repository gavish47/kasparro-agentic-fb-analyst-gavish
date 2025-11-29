import pandas as pd
class EvaluatorAgent:
    def __init__(self, config):
        self.config = config

    def validate(self, df, hypotheses):
        validated = []
        for h in hypotheses:
            camp = h.get("campaign")
            g = df[df['campaign_name']==camp]
            evidence = {}
            # simple checks
            evidence['avg_ctr'] = float(g['ctr'].mean())
            evidence['total_spend'] = float(g['spend'].sum())
            # confidence heuristics
            conf = 0.5
            if evidence['avg_ctr'] < self.config.get('low_ctr_threshold',0.02):
                conf += 0.3
            if evidence['total_spend'] > self.config.get('min_spend_for_analysis',50):
                conf += 0.2
            h['evidence'] = evidence
            h['confidence'] = round(min(conf,0.99),2)
            validated.append(h)
        return validated