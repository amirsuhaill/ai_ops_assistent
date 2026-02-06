# 🚀 AI Operations Assistant

A multi-agent AI system that understands natural language tasks, plans execution, fetches real data via APIs, and returns structured answers.

## 🎯 What This Does

This is **not** ChatGPT. This is a **mini team of AI agents**, each with a clear job:

```
User Input
    ↓
Planner Agent  → Creates execution plan (LLM-powered)
    ↓
Executor Agent → Calls APIs (GitHub, Weather)
    ↓
Verifier Agent → Validates & formats results (LLM-powered)
    ↓
Final Answer
```

---

## 🏗️ Architecture

### Agent Responsibilities

| Agent | Role | Uses LLM? | Responsibility |
|-------|------|-----------|----------------|
| **Planner** | Strategic Thinker | ✅ Yes | Converts natural language → JSON plan |
| **Executor** | Action Performer | ❌ No | Executes plan using tools |
| **Verifier** | Quality Controller | ✅ Yes | Validates completeness & formats output |

### Tools & APIs Integrated

| Tool | API | Purpose | Authentication |
|------|-----|---------|----------------|
| **GitHub Tool** | GitHub REST API v3 | Search repositories by query, stars, language | Optional token (higher rate limits) |
| **Weather Tool** | OpenWeatherMap API | Get current weather for any city | Required API key |

### Project Structure

```
ai_ops_assistant/
│
├── agents/
│   ├── planner.py      # Planner Agent (LLM-powered)
│   ├── executor.py     # Executor Agent (pure execution)
│   └── verifier.py     # Verifier Agent (LLM-powered)
│
├── tools/
│   ├── github_tool.py  # GitHub API integration
│   └── weather_tool.py # OpenWeatherMap API integration
│
├── llm/
│   ├── client.py       # OpenAI API wrapper
│   └── prompts.py      # Agent prompts
│
├── app.py              # Streamlit web interface
├── main.py             # CLI interface
├── requirements.txt    # Dependencies
└── .env.example        # API key template
```

---

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8+
- OpenAI API key ([Get it here](https://platform.openai.com/api-keys))
- OpenWeatherMap API key ([Get free tier](https://openweathermap.org/api))
- GitHub token (optional, [for higher rate limits](https://github.com/settings/tokens))

### Installation Steps

```bash
# 1. Navigate to project directory
cd ai_ops_assistant

# 2. Create virtual environment
python3 -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env and add your API keys (see below)
```

### Environment Variables Required

Create a `.env` file in the project root with the following:

```bash
# Required: OpenAI API Key
OPENAI_API_KEY=sk-your-openai-key-here

# Required: OpenWeatherMap API Key
OPENWEATHER_API_KEY=your-openweather-key-here

# Optional: GitHub Token (for higher rate limits)
GITHUB_TOKEN=ghp-your-github-token-here
```

**Where to get API keys:**
- **OpenAI**: https://platform.openai.com/api-keys (requires account)
- **OpenWeatherMap**: https://openweathermap.org/api (free tier available)
- **GitHub**: https://github.com/settings/tokens (optional, increases rate limit from 60 to 5000 requests/hour)

---

## 🎮 Running the Project

### Option 1: Web Interface (Recommended)

```bash
python3 -m streamlit run app.py
```

This will open a browser at `http://localhost:8501` with an interactive UI.

**Features:**
- Interactive web interface
- Visual step-by-step execution
- Example prompts
- Download results as JSON/TXT

### Option 2: Command Line Interface

```bash
# Interactive mode
python main.py

# Direct command
python main.py "Find popular Python repos and weather in Bangalore"
```

---

## 💡 Example Prompts to Test

### 1. GitHub Only
```
Find top 5 popular Python repositories
```
**Expected**: List of Python repos with stars, descriptions, URLs

### 2. Weather Only
```
What's the weather in Tokyo?
```
**Expected**: Current temperature, condition, humidity for Tokyo

### 3. Combined Request
```
Find popular machine learning repos and tell me the weather in San Francisco
```
**Expected**: ML repos + SF weather in formatted response

### 4. Multiple Cities
```
Compare weather in London and Paris
```
**Expected**: Weather data for both cities

### 5. Specific Technology
```
Show me trending JavaScript frameworks on GitHub
```
**Expected**: Popular JavaScript framework repositories

---

## 🔧 How It Works

### 1. Planner Agent (`agents/planner.py`)

**Input:** Natural language task  
**Process:** Uses LLM (GPT-4o-mini) to decompose into steps  
**Output:** JSON plan

```json
{
  "steps": [
    {
      "id": 1,
      "action": "search_github",
      "params": {"query": "python", "sort": "stars", "limit": 5}
    },
    {
      "id": 2,
      "action": "get_weather",
      "params": {"city": "Bangalore"}
    }
  ]
}
```

### 2. Executor Agent (`agents/executor.py`)

**Input:** JSON plan from Planner  
**Process:** Routes each step to appropriate tool (no LLM)  
**Output:** Raw results from APIs

```python
{
  "search_github": [
    {"name": "awesome-python", "stars": 180000, "description": "..."}
  ],
  "get_weather": {
    "city": "Bangalore", "temperature": 29, "condition": "Cloudy"
  }
}
```

### 3. Verifier Agent (`agents/verifier.py`)

**Input:** Original task + Executor results  
**Process:** Uses LLM to validate completeness and format  
**Output:** User-friendly formatted response

---

## ⚠️ Known Limitations & Tradeoffs

### Limitations

1. **API Rate Limits**
   - GitHub: 60 requests/hour without token, 5000 with token
   - OpenWeatherMap: 1000 requests/day on free tier
   - OpenAI: Depends on your plan

2. **Tool Scope**
   - Only GitHub and Weather APIs currently integrated
   - Cannot perform complex multi-step reasoning across tools
   - No memory between requests (stateless)

3. **LLM Dependency**
   - Requires OpenAI API (costs money per request)
   - Planning quality depends on LLM prompt engineering
   - Occasional JSON parsing failures from LLM responses

4. **Error Handling**
   - Partial failures return partial results (not always ideal)
   - No automatic retry logic for transient failures
   - Network timeouts set to 10 seconds (may be too short for slow connections)

### Design Tradeoffs

| Tradeoff | Choice Made | Reason |
|----------|-------------|--------|
| **LLM Model** | GPT-4o-mini instead of GPT-4 | Cost efficiency (10x cheaper) with acceptable quality |
| **Execution** | Sequential instead of parallel | Simpler implementation, easier debugging |
| **Error Strategy** | Partial results instead of fail-fast | Better user experience with degraded functionality |
| **Tool Registry** | Static dict instead of dynamic discovery | Simpler, more predictable, sufficient for demo |
| **State Management** | Stateless instead of conversation memory | Simpler architecture, no database needed |

### Future Improvements

- Add caching layer for API responses
- Implement parallel execution for independent steps
- Add more tools (News, Stock, Wikipedia APIs)
- Support conversation history/context
- Add unit and integration tests
- Implement retry logic with exponential backoff
- Add cost tracking and budget limits
- Deploy as REST API with FastAPI

---

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- Ensure `.env` file exists in project root
- Check that `OPENAI_API_KEY` is set correctly
- Activate virtual environment: `source env/bin/activate`

### "Weather API request failed"
- Verify `OPENWEATHER_API_KEY` in `.env`
- Check city name spelling (use English names)
- Ensure internet connection is active

### "GitHub rate limit exceeded"
- Add `GITHUB_TOKEN` to `.env` for higher limits
- Wait for rate limit reset (1 hour)
- Reduce number of repos requested

### Streamlit won't start
- Ensure Streamlit is installed: `pip install streamlit`
- Check port 8501 is not in use
- Try: `python3 -m streamlit run app.py --server.port 8502`

---

## 📊 Evaluation Criteria Mapping

| Requirement | Implementation |
|-------------|----------------|
| Agent Design | ✅ Clear Planner/Executor/Verifier separation |
| LLM Usage | ✅ Strategic use in Planner + Verifier only |
| API Integration | ✅ GitHub + Weather with error handling |
| Code Clarity | ✅ Clean folders, focused files, docstrings |
| Working Demo | ✅ Web UI + CLI, runs with one command |
| Documentation | ✅ Comprehensive README with examples |
| Error Handling | ✅ Graceful degradation, partial results |
| Setup | ✅ Simple setup with `.env` and `requirements.txt` |

---

## 📝 License

MIT License - Feel free to use for learning and projects!

---

## 🤝 Contributing

This is a learning project demonstrating multi-agent architecture. Suggestions and improvements welcome!

---

**Built with:** Python, OpenAI GPT-4o-mini, GitHub API, OpenWeatherMap API, Streamlit

**Mental Model:** Think (Planner) → Act (Executor) → Check (Verifier)

**Run with:** `python3 -m streamlit run app.py` or `python main.py`
