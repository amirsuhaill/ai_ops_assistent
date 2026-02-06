"""
Planner Agent Module
Converts natural language user requests into structured JSON plans.
Uses LLM to decompose tasks into executable steps.
"""

import json
from llm import llm_client, PLANNER_PROMPT


class PlannerAgent:
    """
    Strategic thinking agent.
    Responsibility: Convert user task → JSON plan
    LLM Usage: Yes
    """
    
    @staticmethod
    def plan(user_task: str) -> dict:
        """
        Create a structured plan from user's natural language request.
        
        Args:
            user_task: Natural language description of what user wants
        
        Returns:
            Dictionary with 'steps' list, each containing id, action, params
        
        Example:
            plan = PlannerAgent.plan("Find Python repos and weather in NYC")
            # Returns: {"steps": [{"id": 1, "action": "search_github", ...}, ...]}
        """
        try:
            # Format prompt with user task
            prompt = PLANNER_PROMPT.format(user_task=user_task)
            
            # Call LLM
            response = llm_client.call_llm(prompt, temperature=0.3)
            
            # Parse JSON response
            # Remove markdown code blocks if present
            response = response.strip()
            if response.startswith("```"):
                # Extract JSON from markdown code block
                lines = response.split("\n")
                response = "\n".join(lines[1:-1])  # Remove first and last lines
            
            plan = json.loads(response)
            
            # Validate plan structure
            if "steps" not in plan:
                raise ValueError("Plan missing 'steps' field")
            
            if not isinstance(plan["steps"], list):
                raise ValueError("'steps' must be a list")
            
            # Validate each step
            for step in plan["steps"]:
                if not all(key in step for key in ["id", "action", "params"]):
                    raise ValueError(f"Step missing required fields: {step}")
            
            return plan
        
        except json.JSONDecodeError as e:
            # LLM returned invalid JSON
            return {
                "error": f"Failed to parse plan as JSON: {str(e)}",
                "raw_response": response,
                "steps": []
            }
        
        except Exception as e:
            return {
                "error": f"Planning failed: {str(e)}",
                "steps": []
            }
