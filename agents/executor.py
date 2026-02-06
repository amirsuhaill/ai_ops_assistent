"""
Executor Agent Module
Executes plans by routing actions to appropriate tools.
No LLM usage - pure execution logic.
"""

from tools import GitHubTool, WeatherTool


class ExecutorAgent:
    """
    Action performer agent.
    Responsibility: Execute plan steps → Collect results
    LLM Usage: No
    """
    
    # Map action names to tool methods
    TOOL_REGISTRY = {
        "search_github": GitHubTool.search_repos,
        "get_weather": WeatherTool.get_weather
    }
    
    @staticmethod
    def execute(plan: dict) -> dict:
        """
        Execute a plan by calling appropriate tools for each step.
        
        Args:
            plan: Dictionary with 'steps' list from PlannerAgent
        
        Returns:
            Dictionary mapping action names to their results
        
        Example:
            results = ExecutorAgent.execute(plan)
            # Returns: {"search_github": [...], "get_weather": {...}}
        """
        results = {}
        errors = []
        
        try:
            steps = plan.get("steps", [])
            
            if not steps:
                return {
                    "error": "No steps to execute",
                    "results": {}
                }
            
            # Execute each step
            for step in steps:
                step_id = step.get("id", "unknown")
                action = step.get("action")
                params = step.get("params", {})
                
                # Validate action exists
                if action not in ExecutorAgent.TOOL_REGISTRY:
                    errors.append({
                        "step_id": step_id,
                        "error": f"Unknown action: {action}"
                    })
                    continue
                
                # Get the tool function
                tool_function = ExecutorAgent.TOOL_REGISTRY[action]
                
                try:
                    # Execute the tool with parameters
                    result = tool_function(**params)
                    
                    # Store result (use action as key, or action_stepid if duplicate)
                    result_key = action
                    if result_key in results:
                        result_key = f"{action}_{step_id}"
                    
                    results[result_key] = result
                
                except TypeError as e:
                    # Invalid parameters for tool
                    errors.append({
                        "step_id": step_id,
                        "action": action,
                        "error": f"Invalid parameters: {str(e)}"
                    })
                
                except Exception as e:
                    # Tool execution failed
                    errors.append({
                        "step_id": step_id,
                        "action": action,
                        "error": f"Execution failed: {str(e)}"
                    })
            
            # Include errors in results if any occurred
            if errors:
                results["_errors"] = errors
            
            return results
        
        except Exception as e:
            return {
                "error": f"Executor failed: {str(e)}",
                "results": results
            }
