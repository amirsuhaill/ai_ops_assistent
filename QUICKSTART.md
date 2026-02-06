# 🚀 Quick Start Guide

## Run the AI Operations Assistant in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Keys
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your keys:
# OPENAI_API_KEY=sk-your-key-here
# OPENWEATHER_API_KEY=your-key-here
```

**Get API Keys:**
- OpenAI: https://platform.openai.com/api-keys
- OpenWeatherMap: https://openweathermap.org/api

### Step 3: Run the Application
```bash
# Web Interface (Recommended)
python3 -m streamlit run app.py

# OR Command Line
python main.py
```

---

## 🎮 Try These Example Prompts

Once the app is running, try:

1. **"Find top 5 popular Python repositories"**
2. **"What's the weather in Tokyo?"**
3. **"Find machine learning repos and weather in San Francisco"**
4. **"Show me trending JavaScript frameworks"**
5. **"Compare weather in London and Paris"**

---

## 📊 What Happens Behind the Scenes

```
Your Request
    ↓
🧠 Planner Agent (LLM) → Creates step-by-step plan
    ↓
⚙️ Executor Agent → Calls GitHub/Weather APIs
    ↓
✓ Verifier Agent (LLM) → Validates & formats results
    ↓
📊 Beautiful Response
```

---

## ⚠️ Troubleshooting

**"OPENAI_API_KEY not found"**
→ Make sure `.env` file exists and contains your API key

**"Weather API failed"**
→ Check your `OPENWEATHER_API_KEY` in `.env`

**Port already in use**
→ Try: `python3 -m streamlit run app.py --server.port 8502`

---

For full documentation, see [README.md](README.md)
