"""
Verifier Agent Module
Validates execution results and formats final response.
Uses LLM to check completeness and create user-friendly output.
"""

import json
from llm import llm_client, VERIFIER_PROMPT


class VerifierAgent:
    """
    Quality control agent.
    Responsibility: Validate results → Format response
    LLM Usage: Yes
    """
    
    @staticmethod
    def verify(user_task: str, results: dict) -> dict:
        """
        Verify that results answer the user's request and format nicely.
        
        Args:
            user_task: Original user request
            results: Results from ExecutorAgent
        
        Returns:
            Dictionary with complete flag, missing items, and formatted response
        
        Example:
            verification = VerifierAgent.verify(user_task, results)
            # Returns: {"complete": true, "missing": [], "formatted_response": "..."}
        """
        try:
            # Format results as readable JSON string
            results_str = json.dumps(results, indent=2)
            
            # Format prompt
            prompt = VERIFIER_PROMPT.format(
                user_task=user_task,
                results=results_str
            )
            
            # Call LLM
            response = llm_client.call_llm(prompt, temperature=0.5)
            
            # Parse JSON response
            response = response.strip()
            if response.startswith("```"):
                # Extract JSON from markdown code block
                lines = response.split("\n")
                response = "\n".join(lines[1:-1])
            
            verification = json.loads(response)
            
            # Validate structure
            if "formatted_response" not in verification:
                # Fallback: create basic formatted response
                verification["formatted_response"] = VerifierAgent._create_fallback_response(
                    user_task, results
                )
            
            # Ensure all expected fields exist
            verification.setdefault("complete", True)
            verification.setdefault("missing", [])
            
            return verification
        
        except json.JSONDecodeError as e:
            # LLM returned invalid JSON - create fallback
            return {
                "complete": False,
                "missing": ["Failed to parse verification response"],
                "formatted_response": VerifierAgent._create_fallback_response(
                    user_task, results
                ),
                "error": f"JSON parse error: {str(e)}"
            }
        
        except Exception as e:
            return {
                "complete": False,
                "missing": ["Verification failed"],
                "formatted_response": VerifierAgent._create_fallback_response(
                    user_task, results
                ),
                "error": f"Verification error: {str(e)}"
            }
    
    @staticmethod
    def _create_fallback_response(user_task: str, results: dict) -> str:
        """
        Create a basic formatted response when LLM verification fails.
        
        Args:
            user_task: Original user request
            results: Execution results
        
        Returns:
            Basic formatted string
        """
        response_parts = [f"Results for: {user_task}\n"]
        
        for key, value in results.items():
            if key.startswith("_"):
                continue  # Skip internal fields
            
            response_parts.append(f"\n{key.upper()}:")
            
            if isinstance(value, list):
                for item in value:
                    if isinstance(item, dict) and "error" not in item:
                        response_parts.append(f"  - {item}")
                    elif isinstance(item, dict):
                        response_parts.append(f"  - Error: {item.get('error', 'Unknown')}")
            elif isinstance(value, dict):
                if "error" in value:
                    response_parts.append(f"  Error: {value['error']}")
                else:
                    for k, v in value.items():
                        response_parts.append(f"  {k}: {v}")
        
        return "\n".join(response_parts)
