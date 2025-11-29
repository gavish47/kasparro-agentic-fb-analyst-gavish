import json, os
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.creative_agent import CreativeAgent

class Orchestrator:
    def __init__(self, config):
        self.config = config
        self.data_agent = DataAgent(config)
        self.insight_agent = InsightAgent(config)
        self.evaluator = EvaluatorAgent(config)
        self.creative = CreativeAgent(config)

    def run(self, user_query):
        # Load and summarize
        df = self.data_agent.load_data()
        summary = self.data_agent.summarize(df)
        # Generate hypotheses
        hypotheses = self.insight_agent.generate_hypotheses(df, summary)
        # Validate
        validated = self.evaluator.validate(df, hypotheses)
        # Generate creatives for low CTR campaigns
        creatives = self.creative.generate(df, summary)
        # save outputs
        os.makedirs("reports", exist_ok=True)
        open(self.config["insights_output"], "w").write(json.dumps(validated, indent=2))
        open(self.config["creatives_output"], "w").write(json.dumps(creatives, indent=2))
        # simple report
        report = "Report generated on " + str(__import__('datetime').datetime.now()) + "\n\n"
        report += "Top hypotheses:\n"
        for h in validated:
            report += "- {} (confidence: {})\n".format(h["hypothesis"], h.get("confidence","n/a"))
        report += "\nCreatives generated: {}\n".format(len(creatives))
        open(self.config["report_output"], "w").write(report)
        return {"insights": validated, "creatives": creatives}