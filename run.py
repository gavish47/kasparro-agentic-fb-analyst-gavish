import json, yaml, random, os
from src.orchestrator.main import Orchestrator

cfg = yaml.safe_load(open("config/config.yaml"))
o = Orchestrator(cfg)
o.run("Analyze ROAS drop")