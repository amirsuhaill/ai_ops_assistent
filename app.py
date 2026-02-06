"""
AI Operations Assistant - Streamlit Web Interface
Run with: streamlit run app.py
"""

import streamlit as st
from agents import PlannerAgent, ExecutorAgent, VerifierAgent
import json

# Page configuration
st.set_page_config(
    page_title="AI Operations Assistant",
    page_icon="🤖",
    layout="wide"
)

# Title and description
st.title("🤖 AI Operations Assistant")
st.markdown("""
A multi-agent AI system that orchestrates task planning, execution, and verification.
**Architecture**: Planner → Executor → Verifier
""")

# Sidebar with information
with st.sidebar:
    st.header("📚 About")
    st.markdown("""
    ### Agent Roles
    - **🧠 Planner**: Converts your request into structured steps
    - **⚙️ Executor**: Executes steps using APIs
    - **✓ Verifier**: Validates and formats results
    
    ### Available Tools
    - 🐙 GitHub API (search repositories)
    - 🌤️ Weather API (current weather)
    """)
    
    st.header("💡 Example Prompts")
    st.markdown("""
    1. Find popular Python repos
    2. What's the weather in Tokyo?
    3. Show me trending JavaScript frameworks
    4. Find ML repos and weather in NYC
    5. Search for React libraries
    """)
    
    st.header("⚙️ Configuration")
    st.info("Make sure your `.env` file has:\n- OPENAI_API_KEY\n- OPENWEATHER_API_KEY\n- GITHUB_TOKEN (optional)")

# Main input area
st.header("📝 Enter Your Task")
user_task = st.text_area(
    "What would you like to know?",
    placeholder="Example: Find popular Python repos and tell me the weather in Bangalore",
    height=100
)

# Quick example buttons
st.markdown("**Quick Examples:**")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🐍 Python Repos"):
        user_task = "Find top 5 popular Python repositories"
with col2:
    if st.button("🌤️ Weather in NYC"):
        user_task = "What's the weather in New York?"
with col3:
    if st.button("🔥 Both Combined"):
        user_task = "Find popular machine learning repos and weather in San Francisco"

# Execute button
if st.button("🚀 Execute", type="primary", use_container_width=True):
    if not user_task:
        st.error("Please enter a task!")
    else:
        # Create tabs for different stages
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Final Result", "🧠 Planning", "⚙️ Execution", "✓ Verification"])
        
        with tab2:
            st.subheader("🧠 Planning Phase")
            with st.spinner("Planner is analyzing your request..."):
                try:
                    plan = PlannerAgent.plan(user_task)
                    
                    if "error" in plan:
                        st.error(f"Planning failed: {plan['error']}")
                        st.stop()
                    
                    st.success(f"✅ Created plan with {len(plan['steps'])} steps")
                    
                    # Display plan
                    for step in plan['steps']:
                        with st.expander(f"Step {step['id']}: {step['action']}", expanded=True):
                            st.json(step['params'])
                    
                    # Store in session state
                    st.session_state['plan'] = plan
                
                except Exception as e:
                    st.error(f"Planning error: {str(e)}")
                    st.stop()
        
        with tab3:
            st.subheader("⚙️ Execution Phase")
            if 'plan' in st.session_state:
                with st.spinner("Executor is calling APIs..."):
                    try:
                        results = ExecutorAgent.execute(st.session_state['plan'])
                        
                        if "error" in results and not results.get("results"):
                            st.error(f"Execution failed: {results['error']}")
                            st.stop()
                        
                        # Check for partial failures
                        if "_errors" in results:
                            st.warning(f"⚠️ Completed with {len(results['_errors'])} errors")
                            for error in results['_errors']:
                                st.error(f"Step {error.get('step_id')}: {error.get('error')}")
                        else:
                            st.success("✅ All steps executed successfully")
                        
                        # Display results
                        for key, value in results.items():
                            if not key.startswith("_"):
                                with st.expander(f"📦 {key}", expanded=True):
                                    st.json(value)
                        
                        st.session_state['results'] = results
                    
                    except Exception as e:
                        st.error(f"Execution error: {str(e)}")
                        st.stop()
        
        with tab4:
            st.subheader("✓ Verification Phase")
            if 'results' in st.session_state:
                with st.spinner("Verifier is validating results..."):
                    try:
                        verification = VerifierAgent.verify(user_task, st.session_state['results'])
                        
                        if verification.get("complete"):
                            st.success("✅ Task completed successfully!")
                        else:
                            st.warning("⚠️ Task partially completed")
                            if verification.get("missing"):
                                st.info(f"Missing: {', '.join(verification['missing'])}")
                        
                        st.session_state['verification'] = verification
                    
                    except Exception as e:
                        st.error(f"Verification error: {str(e)}")
                        st.stop()
        
        with tab1:
            st.subheader("📊 Final Response")
            if 'verification' in st.session_state:
                # Display formatted response
                st.markdown("---")
                st.markdown(st.session_state['verification'].get('formatted_response', 'No response generated'))
                st.markdown("---")
                
                # Download option
                col1, col2 = st.columns(2)
                with col1:
                    st.download_button(
                        label="📥 Download Results (JSON)",
                        data=json.dumps(st.session_state['results'], indent=2),
                        file_name="ai_ops_results.json",
                        mime="application/json"
                    )
                with col2:
                    st.download_button(
                        label="📥 Download Response (TXT)",
                        data=st.session_state['verification'].get('formatted_response', ''),
                        file_name="ai_ops_response.txt",
                        mime="text/plain"
                    )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <small>Built with Python, OpenAI, GitHub API, and OpenWeatherMap API</small>
</div>
""", unsafe_allow_html=True)
