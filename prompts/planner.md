Planner Agent Prompt:
- Input: user query (e.g., "Analyze ROAS drop"), dataset summary (json), config
- Output: JSON with subtasks: load_data, summarize, generate_hypotheses, validate_hypotheses, generate_creatives
- Structure:
  {
    "task_id": "...",
    "steps": [
      {"name":"load_data","params":{}},
      {"name":"summarize","params":{}},
      {"name":"generate_hypotheses","params":{"focus":"roas"}},
      {"name":"validate_hypotheses","params":{}},
      {"name":"generate_creatives","params":{"for":"low_ctr"}}
    ]
  }