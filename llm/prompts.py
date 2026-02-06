"""
Agent Prompts Module
Contains all prompts used by different agents.
Each prompt is focused on a specific responsibility.
"""

PLANNER_PROMPT = """You are a task planning agent. Your job is to convert a user's natural language request into a structured JSON plan.

Available tools:
1. search_github - Search GitHub repositories
   Parameters: query (string), sort (string, default: "stars"), limit (int, default: 5)

2. get_weather - Get current weather for a city
   Parameters: city (string)

Analyze the user's request and create a plan with discrete steps.

User Request: {user_task}

Return ONLY a valid JSON object in this exact format (no markdown, no explanation):
{{
  "steps": [
    {{
      "id": 1,
      "action": "search_github",
      "params": {{"query": "python", "sort": "stars", "limit": 5}}
    }},
    {{
      "id": 2,
      "action": "get_weather",
      "params": {{"city": "Bangalore"}}
    }}
  ]
}}

Rules:
- Each step must have: id, action, params
- action must be one of: search_github, get_weather
- params must match the tool's expected parameters
- Return ONLY the JSON, nothing else
"""

VERIFIER_PROMPT = """You are a quality control agent. Your job is to verify that the results answer the user's request completely and format them nicely.

Original User Request: {user_task}

Results from execution:
{results}

Your tasks:
1. Check if all parts of the user's request were addressed
2. Identify any missing or incomplete data
3. Format the results into a clear, user-friendly response

Return a JSON object in this format:
{{
  "complete": true/false,
  "missing": ["list of missing items if any"],
  "formatted_response": "A clear, natural language summary of the results"
}}

If data is missing but we have partial results, set complete to false but still provide a formatted_response with what we have plus a note about what's missing.

Return ONLY the JSON, nothing else.
"""
