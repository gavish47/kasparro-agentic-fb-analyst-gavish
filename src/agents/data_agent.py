import pandas as pd
import os
class DataAgent:
    def __init__(self, config):
        self.config = config
        self.path = config.get("data_path")

    def load_data(self):
        return pd.read_csv(self.path, parse_dates=['date'])

    def summarize(self, df):
        # basic summary by campaign
        by_campaign = df.groupby('campaign_name').agg({
            'spend':'sum','impressions':'sum','clicks':'sum','purchases':'sum','revenue':'sum'
        }).reset_index()
        by_campaign['ctr'] = by_campaign['clicks'] / by_campaign['impressions']
        by_campaign['roas'] = by_campaign['revenue'] / by_campaign['spend']
        summary = {
            "n_campaigns": df['campaign_name'].nunique(),
            "total_spend": float(df['spend'].sum()),
            "top_campaigns": by_campaign.sort_values('spend', ascending=False).head(5).to_dict(orient='records')
        }
        return summary