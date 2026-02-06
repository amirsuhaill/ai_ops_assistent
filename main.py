#!/usr/bin/env python3
"""
AI Operations Assistant - Main Orchestrator
Coordinates the flow: Planner → Executor → Verifier
"""

import sys
from agents import PlannerAgent, ExecutorAgent, VerifierAgent


def print_separator():
    """Print a visual separator."""
    print("\n" + "="*70 + "\n")


def run_assistant(user_task: str) -> dict:
    """
    Main orchestration function.
    
    Flow:
    1. Planner converts task to JSON plan
    2. Executor runs the plan using tools
    3. Verifier validates and formats results
    
    Args:
        user_task: Natural language user request
    
    Returns:
        Final verification result with formatted response
    """
    print(f"🤖 AI Operations Assistant")
    print_separator()
    print(f"📝 User Task: {user_task}")
    print_separator()
    
    # STEP 1: Planning
    print("🧠 STEP 1: Planning...")
    try:
        plan = PlannerAgent.plan(user_task)
        
        if "error" in plan:
            print(f"❌ Planning failed: {plan['error']}")
            return {
                "success": False,
                "error": "Planning failed",
                "details": plan
            }
        
        print(f"✅ Plan created with {len(plan['steps'])} steps")
        for step in plan['steps']:
            print(f"   Step {step['id']}: {step['action']} - {step['params']}")
    
    except Exception as e:
        print(f"❌ Planning error: {str(e)}")
        return {
            "success": False,
            "error": f"Planning exception: {str(e)}"
        }
    
    print_separator()
    
    # STEP 2: Execution
    print("⚙️  STEP 2: Executing...")
    try:
        results = ExecutorAgent.execute(plan)
        
        if "error" in results and not results.get("results"):
            print(f"❌ Execution failed: {results['error']}")
            return {
                "success": False,
                "error": "Execution failed",
                "details": results
            }
        
        # Check for partial failures
        if "_errors" in results:
            print(f"⚠️  Execution completed with {len(results['_errors'])} errors")
            for error in results['_errors']:
                print(f"   - Step {error.get('step_id')}: {error.get('error')}")
        else:
            print(f"✅ Execution completed successfully")
        
        print(f"   Results collected: {list(results.keys())}")
    
    except Exception as e:
        print(f"❌ Execution error: {str(e)}")
        return {
            "success": False,
            "error": f"Execution exception: {str(e)}"
        }
    
    print_separator()
    
    # STEP 3: Verification
    print("✓  STEP 3: Verifying...")
    try:
        verification = VerifierAgent.verify(user_task, results)
        
        if verification.get("complete"):
            print("✅ Verification: Task completed successfully")
        else:
            print("⚠️  Verification: Task partially completed")
            if verification.get("missing"):
                print(f"   Missing: {', '.join(verification['missing'])}")
        
        print_separator()
        print("📊 FINAL RESPONSE:")
        print_separator()
        print(verification.get("formatted_response", "No response generated"))
        print_separator()
        
        return {
            "success": True,
            "verification": verification,
            "raw_results": results
        }
    
    except Exception as e:
        print(f"❌ Verification error: {str(e)}")
        # Still return results even if verification failed
        return {
            "success": True,
            "error": f"Verification failed: {str(e)}",
            "raw_results": results
        }


def main():
    """Main entry point for CLI usage."""
    print("\n" + "="*70)
    print("  🚀 AI Operations Assistant")
    print("  Multi-Agent System: Planner → Executor → Verifier")
    print("="*70 + "\n")
    
    # Check if task provided as command line argument
    if len(sys.argv) > 1:
        user_task = " ".join(sys.argv[1:])
    else:
        # Interactive mode
        print("Enter your task (or 'quit' to exit):")
        print("Example: Find popular Python repos and tell me weather in Bangalore")
        print()
        user_task = input("Your task: ").strip()
        
        if user_task.lower() in ['quit', 'exit', 'q']:
            print("Goodbye! 👋")
            return
    
    if not user_task:
        print("❌ No task provided. Exiting.")
        return
    
    # Run the assistant
    result = run_assistant(user_task)
    
    # Exit with appropriate code
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
